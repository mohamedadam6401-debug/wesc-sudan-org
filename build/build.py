#!/usr/bin/env python3
"""
WESC static site generator.
Content lives in ACTIVITIES and the page builders below; pages are emitted
into public/. This is the same content model the admin panel will write to.
"""
import html, os, pathlib, shutil

OUT = pathlib.Path(__file__).parent / "public"

# Visible "‹ … ›" placeholder notes. True while drafting with Mohamed,
# False for anything that goes on the public domain.
DRAFT_NOTES = False

# ── helpers ────────────────────────────────────────────────────────────────
def esc(s): return html.escape(s, quote=True)

def T(ar, en, tag="p", cls=None, **attrs):
    """Bilingual element. Arabic is the operative text and renders by default."""
    a = f' class="{cls}"' if cls else ""
    for k, v in attrs.items():
        a += f' {k.replace("_","-")}="{esc(v)}"'
    return f'<{tag}{a} data-ar="{esc(ar)}" data-en="{esc(en)}">{esc(ar)}</{tag}>'

# ── the content model ──────────────────────────────────────────────────────
AREAS = {
    "climate":   ("المناخ والطاقة المتجددة", "Climate and renewable energy"),
    "education": ("التعليم والتدريب البيئي", "Environmental education and training"),
    "waste":     ("النفايات والتلوث",        "Waste and pollution"),
}

ACTIVITIES = [
 dict(slug="founding-2022", date="2022-05-05", year=2022, area="education", feature=False,
   ar_t="تأسيس النادي", en_t="The club is founded",
   ar_s="جمعية طلابية علمية في كلية هندسة موارد المياه والهندسة البيئية بجامعة السودان للعلوم والتكنولوجيا.",
   en_s="Founded as a student scientific association at the College of Water Resources and Environmental Engineering, Sudan University of Science and Technology."),
 dict(slug="induction-2022", shots=[("gallery/wesc-214202211131168.jpg", 'جلسات داخل الكلية', 'Sessions inside the college'), ("gallery/wesc-214202254464497.jpg", 'جلسات داخل الكلية', 'Sessions inside the college'), ("gallery/wesc-214202291131160.jpg", 'جلسات داخل الكلية', 'Sessions inside the college'), ("gallery/wesc-214202314464491.jpg", 'جلسات داخل الكلية', 'Sessions inside the college'), ("gallery/wesc-214202344464488.jpg", 'جلسات داخل الكلية', 'Sessions inside the college'), ("gallery/wesc-214202391131150.jpg", 'جلسات داخل الكلية', 'Sessions inside the college'), ("gallery/wesc-214202424464480.jpg", 'جلسات داخل الكلية', 'Sessions inside the college')], venue=('كلية هندسة موارد المياه والهندسة البيئية', 'College of Water Resources and Environmental Engineering'), date="2022-06-17", year=2022, area="education", feature=False,
   ar_t="البرنامج التنويري لطلاب المستوى الأول", en_t="Induction programme for first-year students",
   ar_s="أول نشاط للنادي بعد انطلاقه — برنامج تعريفي شامل لطلاب المستوى الأول بالكلية.",
   en_s="The club's first activity after launch — a full orientation programme for the college's first-year students."),
 dict(slug="agm-2022", venue=('كلية هندسة موارد المياه والهندسة البيئية', 'College of Water Resources and Environmental Engineering'), date="2022-06-30", year=2022, area="education", feature=False,
   ar_t="الجمعية العمومية السنوية الأولى", en_t="First Annual General Assembly",
   ar_s="أول جمعية عمومية للنادي، وبداية بنائه المؤسسي.",
   en_s="The club's first general assembly, and the start of its institutional structure."),
 dict(slug="point-of-view-2022", date="2022-07-02", year=2022, area="education", feature=False,
   ar_t="سلسلة Point of View", en_t="Point of View series",
   ar_s="سلسلة حلقات دورية ينتجها النادي حول قضايا المياه والبيئة.",
   en_s="A recurring episode series produced by the club on water and environmental issues."),
 dict(slug="arab-science-week-2022", shots=[("gallery/wesc-173184968566226.jpg", 'أسبوع العلوم العربي والزيارة الميدانية لمحطة المنارة، أكتوبر ٢٠٢٢', 'Arab Science Week and the field visit to Al-Manara treatment plant, October 2022'), ("gallery/wesc-180345694516820.jpg", 'أسبوع العلوم العربي والزيارة الميدانية لمحطة المنارة، أكتوبر ٢٠٢٢', 'Arab Science Week and the field visit to Al-Manara treatment plant, October 2022'), ("gallery/wesc-181348171083239.jpg", 'أسبوع العلوم العربي والزيارة الميدانية لمحطة المنارة، أكتوبر ٢٠٢٢', 'Arab Science Week and the field visit to Al-Manara treatment plant, October 2022'), ("gallery/wesc-181348197749903.jpg", 'أسبوع العلوم العربي والزيارة الميدانية لمحطة المنارة، أكتوبر ٢٠٢٢', 'Arab Science Week and the field visit to Al-Manara treatment plant, October 2022'), ("gallery/wesc-181348241083232.jpg", 'أسبوع العلوم العربي والزيارة الميدانية لمحطة المنارة، أكتوبر ٢٠٢٢', 'Arab Science Week and the field visit to Al-Manara treatment plant, October 2022'), ("gallery/wesc-181348277749895.jpg", 'أسبوع العلوم العربي والزيارة الميدانية لمحطة المنارة، أكتوبر ٢٠٢٢', 'Arab Science Week and the field visit to Al-Manara treatment plant, October 2022'), ("gallery/wesc-181348317749891.jpg", 'أسبوع العلوم العربي والزيارة الميدانية لمحطة المنارة، أكتوبر ٢٠٢٢', 'Arab Science Week and the field visit to Al-Manara treatment plant, October 2022'), ("gallery/wesc-181348404416549.jpg", 'أسبوع العلوم العربي والزيارة الميدانية لمحطة المنارة، أكتوبر ٢٠٢٢', 'Arab Science Week and the field visit to Al-Manara treatment plant, October 2022'), ("gallery/wesc-181348434416546.jpg", 'أسبوع العلوم العربي والزيارة الميدانية لمحطة المنارة، أكتوبر ٢٠٢٢', 'Arab Science Week and the field visit to Al-Manara treatment plant, October 2022'), ("gallery/wesc-181348461083210.jpg", 'أسبوع العلوم العربي والزيارة الميدانية لمحطة المنارة، أكتوبر ٢٠٢٢', 'Arab Science Week and the field visit to Al-Manara treatment plant, October 2022'), ("gallery/wesc-181354547749268.jpg", 'أسبوع العلوم العربي والزيارة الميدانية لمحطة المنارة، أكتوبر ٢٠٢٢', 'Arab Science Week and the field visit to Al-Manara treatment plant, October 2022'), ("gallery/wesc-181798874371502.jpg", 'أسبوع العلوم العربي والزيارة الميدانية لمحطة المنارة، أكتوبر ٢٠٢٢', 'Arab Science Week and the field visit to Al-Manara treatment plant, October 2022'), ("gallery/wesc-191364443414945.jpg", 'أسبوع العلوم العربي والزيارة الميدانية لمحطة المنارة، أكتوبر ٢٠٢٢', 'Arab Science Week and the field visit to Al-Manara treatment plant, October 2022'), ("gallery/wesc-191364456748277.jpg", 'أسبوع العلوم العربي والزيارة الميدانية لمحطة المنارة، أكتوبر ٢٠٢٢', 'Arab Science Week and the field visit to Al-Manara treatment plant, October 2022'), ("gallery/wesc-194290146455708.jpg", 'أسبوع العلوم العربي والزيارة الميدانية لمحطة المنارة، أكتوبر ٢٠٢٢', 'Arab Science Week and the field visit to Al-Manara treatment plant, October 2022')], venue=('جامعة السودان للعلوم والتكنولوجيا · وزيارة ميدانية لمحطة المنارة لتنقية المياه', 'Sudan University of Science and Technology, with a field visit to Al-Manara water treatment plant'), body=[('على مدى أسبوعين في أكتوبر ٢٠٢٢، شارك النادي في أسبوع العلوم العربي بعدة فعاليات، منها محاضرة أونلاين مع المهندس عبدالودود البشير، وفعالية مشتركة مع تكامل الجمعيات الهندسية بالجامعة، واختُتم الأسبوع في الخامس والعشرين من أكتوبر.', "Across two weeks in October 2022 the club took part in Arab Science Week with several sessions, including an online lecture with Eng. Abdelwadood Albashir and a joint event with the university's federation of engineering societies. The week closed on 25 October."), ('كان هذا أول عمل للنادي خارج حدود الكلية — بالشراكة مع جمعيات أخرى وبجمهور أوسع من طلاب القسم.', "This was the club's first work beyond the boundaries of its own college — in partnership with other societies and in front of an audience wider than its own department.")], date="2022-10-11", year=2022, area="education", feature=True,
   ar_t="أسبوع العلوم العربي", en_t="Arab Science Week",
   ar_s="شارك النادي بعدة فعاليات على مدى أسبوعين، منها محاضرة أونلاين مع م. عبدالودود البشير، وفعالية مشتركة مع تكامل الجمعيات الهندسية بالجامعة.",
   en_s="The club ran several sessions across two weeks, including an online lecture with Eng. Abdelwadood Albashir and a joint event with the university's engineering societies."),
 dict(slug="electrolysis-2022", shots=[("gallery/wesc-183272640890792.jpg", 'لوحات معرض التحليل الكهربي', 'Panels from the electrolysis exhibit'), ("gallery/wesc-183274597557263.jpg", 'لوحات معرض التحليل الكهربي', 'Panels from the electrolysis exhibit'), ("gallery/wesc-183274624223927.jpg", 'لوحات معرض التحليل الكهربي', 'Panels from the electrolysis exhibit')], venue=('معرض أسبوع العلوم العربي، جامعة السودان للعلوم والتكنولوجيا', 'The Arab Science Week exhibition, Sudan University of Science and Technology'), date="2022-10-13", year=2022, area="education", feature=True,
   ar_t="معرض التحليل الكهربي", en_t="The electrolysis exhibit",
   ar_s="جهاز تحليل كهربي بناه أعضاء النادي وعرضوه ضمن أسبوع العلوم العربي، يفصل الماء المالح إلى غازاته بالتيار المستمر.",
   en_s="An electrolysis rig built by club members and demonstrated during Arab Science Week, separating brine into its gases using direct current.",
   body=[("بنى أعضاء النادي جهاز تحليل كهربي وعرضوه على طاولة في الهواء الطلق ضمن معرض أسبوع العلوم العربي. الفكرة بسيطة والنتيجة مرئية: تمرير تيار كهربي مستمر في محلول ملحي يفصله إلى غازاته، فترى الفقاعات تتصاعد على القطبين أمامك مباشرة.",
          "Club members built an electrolysis rig and demonstrated it on an outdoor table at the Arab Science Week exhibition. The idea is simple and the result is visible: pass a direct current through a brine solution and it separates into its gases, with bubbles rising at both electrodes in front of you."),
         ("التحليل الكهربي تقنية تستخدم التيار المستمر لدفع تفاعل كيميائي غير تلقائي. عند المصعد يتأكسد الكلوريد فينتج غاز الكلور، وعند المهبط يُختزل الماء فينتج الهيدروجين وأيونات الهيدروكسيد، وتبقى في المحلول هيدروكسيد الصوديوم: ٢NaCl + ٢H₂O ← ٢NaOH + H₂ + Cl₂.",
          "Electrolysis uses direct current to drive a chemical reaction that would not happen on its own. At the anode, chloride is oxidised to chlorine gas; at the cathode, water is reduced to hydrogen and hydroxide ions, leaving sodium hydroxide in solution: 2NaCl + 2H₂O → 2NaOH + H₂ + Cl₂."),
         ("العرض شرح أيضاً أين يُستخدم هذا صناعياً: إنتاج الكلور وهيدروكسيد الصوديوم، وكلورات الصوديوم والبوتاسيوم، والمركبات العضوية المعالجة بالفلور، والهيدروجين كوقود لخلايا الوقود، وإزالة الصدأ وتنظيف العملات المعدنية القديمة.",
          "The exhibit also set out where this is used industrially: producing chlorine and sodium hydroxide, sodium and potassium chlorates, fluorinated organic compounds, hydrogen as a fuel-cell fuel, and removing rust or cleaning old coins and metal objects."),
         ("وهو من أوائل التفاعلات التي درسها العلماء كهربائياً: بعد عمود فولتا بقليل، مرّر كارلايل ونيكلسون تياراً في الماء عام ١٨٠٠ ولاحظوا تصاعد الهيدروجين والأكسجين.",
          "It is also one of the first reactions studied electrically: shortly after Volta's pile, Carlisle and Nicholson passed a current through water in 1800 and observed hydrogen and oxygen bubbling off.")]),
 dict(slug="research-day-2023", shots=[("gallery/wesc-222313046986751.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-223554906862565.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-224021630149226.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-224056420145747.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-224084686809587.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-224138953470827.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-224195506798505.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-224219366796119.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-224747680076621.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-224747686743287.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-224747730076616.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-224747750076614.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-224747826743273.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-224747843409938.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-224747866743269.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-224747910076598.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-224747926743263.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-224747963409926.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-224747983409924.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-224748013409921.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-224748040076585.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-224748076743248.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-224748096743246.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-224748116743244.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-224748163409906.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-224748183409904.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-224748216743234.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-224748236743232.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-224748260076563.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-224748296743226.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-224748343409888.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-224748393409883.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-224748410076548.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-224748443409878.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-224748453409877.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-224748490076540.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-225571816660874.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-225571829994206.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-225571863327536.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-225571879994201.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-225571909994198.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-225571949994194.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-225571969994192.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023'), ("gallery/wesc-225573096660746.jpg", 'اليوم العالمي للمياه ويوم البحث العلمي، قاعة الشهيد، مارس ٢٠٢٣', 'World Water Day and the scientific research day, Al-Shaheed Hall, March 2023')], venue=('قاعة الشهيد، الجناح الغربي، جامعة السودان للعلوم والتكنولوجيا', 'Al-Shaheed Hall, West Wing, Sudan University of Science and Technology'), papers=[('تصميم شبكة مياه شرب بحي الهدى مربع ١١ وتركيب عدادات المياه الذكية', 'Design of a drinking-water network for Al-Huda neighbourhood, Block 11, with smart water meters', 'م. ايلاف حسيب، م. محمد الدودو', 'Eng. Ilaf Haseeb, Eng. Mohamed Al-Dodo'), ('تصميم إمداد مياه وصرف صحي لمبنى مجمع الكليات الطبية بجامعة السودان للعلوم والتكنولوجيا', 'Water supply and sanitation design for the Medical Colleges complex at Sudan University of Science and Technology', 'م. ونام هاشم مالك', 'Eng. Wanam Hashim Malik'), ('تطوير وتصميم وحدة مقطر شمسي جديدة لتحلية المياه المالحة', 'Developing and designing a new solar still unit for desalinating saline water', 'م. مبارك أسامة', 'Eng. Mubarak Osama'), ('دراسة مورفولوجيا النيل الأزرق باستخدام نظم المعلومات الجغرافية — حالة الجديد الثورة (١)، السودان', 'Study of Blue Nile river morphology using GIS — case study, Elgadeed Althowra (1), Sudan', 'م. مدثر بانقا، م. محمد جلال', 'Eng. Mudathir Banaga, Eng. Mohamed Jalal'), ('تحديد المناطق المحتملة للمياه الجوفية بمنطقة الخرطوم بحري باستخدام نظم المعلومات الجغرافية والاستشعار عن بُعد والتحليل الهرمي', 'Identifying potential groundwater zones in Khartoum North using GIS, remote sensing and AHP', 'م. أحمد محمد علي، م. حمزة عبد اللطيف', 'Eng. Ahmed Mohamed Ali, Eng. Hamza Abdellatif'), ('دراسة استراتيجية للفيضان بين مدينتي الخرطوم وشندي باستخدام برنامج HEC-HMS', 'A strategic flood study between Khartoum and Shendi using HEC-HMS', 'م. نجوى محمد آدم', 'Eng. Najwa Mohamed Adam')], body=[('في مارس ٢٠٢٣، قبل أسابيع من اندلاع الحرب، نظّم فريق من أعضاء النادي يوم البحث العلمي: دعوة مفتوحة لتقديم الأوراق البحثية، ثم يوم كامل لعرضها ومناقشتها أمام الطلاب وأعضاء هيئة التدريس.', 'In March 2023, weeks before the war began, a team of club members organised a scientific research day: an open call for papers, then a full day of presentations and discussion in front of students and faculty.'), ('كانت الفكرة أن يكتب طلاب الهندسة ويعرضوا أعمالهم في بيئة أقرب إلى المؤتمر منها إلى قاعة الامتحان — أن يدافعوا عن نتائجهم ويجيبوا على الأسئلة. أُعلنت الأوراق في التاسع عشر من مارس، وعُقد اليوم في العشرين، وكُرّم الفريق المنظّم في الثاني والعشرين.', 'The idea was that engineering students should write and present their own work in something closer to a conference than an exam hall — defending findings and taking questions. Papers were announced on 19 March, the day itself was held on 20 March, and the organising team was credited on 22 March.')], date="2023-03-20", year=2023, area="education", feature=True,
   ar_t="يوم البحث العلمي — اليوم العالمي للمياه", en_t="Scientific research day — World Water Day",
   ar_s="دعوة لتقديم الأوراق البحثية، ثم يوم كامل لعرضها ومناقشتها، نظّمه فريق من أعضاء النادي.",
   en_s="A call for papers followed by a full day of presentations and discussion, organised by a team of club members."),
 dict(slug="un-water-2023", shots=[("gallery/wesc-229515912933131.jpg", 'الجمعية العامة للأمم المتحدة', 'The United Nations General Assembly')], date="2023-03-29", year=2023, area="climate", feature=False,
   ar_t="مؤتمر الأمم المتحدة للمياه", en_t="UN Water Conference",
   ar_s="تعليق النادي على مخرجات مؤتمر الأمم المتحدة للمياه وكلمة رئيس الجمعية العامة تشابا كوروشي.",
   en_s="The club's commentary on the UN Water Conference and the address by General Assembly President Csaba Kőrösi."),
 dict(slug="moringa-2023", shots=[("gallery/wesc-297582786126443.jpg", 'جلسات التوعية: البدائل النباتية لتنقية مياه الشرب', 'Awareness sessions: plant-based alternatives for purifying drinking water'), ("gallery/wesc-298670536017668.jpg", 'جلسات التوعية: البدائل النباتية لتنقية مياه الشرب', 'Awareness sessions: plant-based alternatives for purifying drinking water'), ("gallery/wesc-298670576017664.jpg", 'جلسات التوعية: البدائل النباتية لتنقية مياه الشرب', 'Awareness sessions: plant-based alternatives for purifying drinking water')], body=[('أخرجت الحرب معظم محطات التنقية في الخرطوم عن الخدمة، ودفعت مئات الآلاف إلى مناطق لا تصلها شبكة مياه معالجة أصلاً. السؤال الذي وصل إلى النادي كان عملياً: كيف يشرب الناس؟', "The war put most of Khartoum's treatment plants out of service and pushed hundreds of thousands into areas that had no treated water supply to begin with. The question reaching the club was a practical one: how do people drink?"), ('نشر النادي في يوليو ٢٠٢٣ سلسلة إرشادات عن التنقية بالمواد المتاحة محلياً. بذور المورينجا — «الشجرة المعجزة» — تُطحن وتُستخدم كمادة تخثير طبيعية تجمع العوالق في الماء فتترسّب. وإلى جانبها البامية والصبار والحلبة، وكلها متوفرة في الأسواق المحلية ولا تحتاج كهرباء ولا معدات.', 'In July 2023 the club published guidance on purification using locally available materials. Moringa seeds — the “miracle tree” — are ground and used as a natural coagulant that binds suspended particles so they settle out. Alongside them, okra, cactus and fenugreek, all available in local markets, none requiring electricity or equipment.'), ('هذه ليست بدائل عن محطة تنقية. هي ما يمكن فعله حين لا توجد محطة.', 'These are not substitutes for a treatment plant. They are what can be done when there is no plant.')], date="2023-07-28", year=2023, area="waste", feature=True,
   ar_t="تنقية المياه بلا محطات: المورينجا والبدائل النباتية",
   en_t="Purifying water without treatment plants: Moringa and plant-based filters",
   ar_s="بعد أن أخرجت الحرب معظم محطات التنقية عن الخدمة وشرّدت الناس إلى مناطق نائية، نشر النادي إرشادات عملية لتنقية مياه الشرب ببذور المورينجا، والبامية والصبار والحلبة.",
   en_s="After the war put most treatment plants out of service and displaced people to remote areas, the club published practical guidance on purifying drinking water with Moringa seeds, and with okra, cactus and fenugreek."),
 dict(slug="double-disaster-2023", shots=[("gallery/wesc-302234108994644.jpg", 'الحرب وموسم الأمطار', 'The war and the rainy season'), ("gallery/wesc-303934175491304.jpg", 'الحرب وموسم الأمطار', 'The war and the rainy season')], body=[('في أغسطس ٢٠٢٣ التقى في السودان خطران: حرب مستمرة منذ أربعة أشهر، وموسم أمطار وفيضانات يأتي كل عام في موعده بلا اعتبار لما يجري.', 'In August 2023 two hazards met in Sudan: a war four months old, and a rainy and flood season that arrives on schedule every year regardless of what else is happening.'), ('نشر النادي سلسلة عن هذا التقاطع تحديداً — ماذا يعني أن تُضرب البنية التحتية للمياه والصرف مرتين، وماذا يترتب على ذلك بالنسبة للمجتمعات النازحة التي تعيش في مبانٍ غير مهيأة أو في العراء.', 'The club published a series on that intersection specifically — what it means for water and sanitation infrastructure to be hit twice over, and what follows for displaced communities living in unsuitable buildings or in the open.')], date="2023-08-04", year=2023, area="climate", feature=True,
   ar_t="كارثة مزدوجة: الحرب وموسم الأمطار", en_t="A double disaster: war and the rainy season",
   ar_s="سلسلة منشورات عن تقاطع الحرب مع موسم الأمطار والفيضانات، وما يعنيه ذلك للمجتمعات النازحة.",
   en_s="A series on the war colliding with the rainy season and floods, and what that means for displaced communities."),
 dict(slug="flood-health-2023", shots=[("gallery/wesc-309661758251879.jpg", 'المخاطر الصحية للفيضانات', 'The health risks of flooding')], date="2023-08-18", year=2023, area="waste", feature=False,
   ar_t="المخاطر الصحية للفيضانات", en_t="The health risks of flooding",
   ar_s="إرشادات عامة حول الأمراض المنقولة بالمياه ومخاطر الفيضانات على الصحة العامة.",
   en_s="Public guidance on waterborne disease and the public-health risks that follow flooding."),
 dict(slug="hydroponics-2023", shots=[("gallery/wesc-327844399766948.jpg", 'تكنولوجيا الزراعة المائية', 'Hydroponics')], date="2023-09-21", year=2023, area="climate", feature=False,
   ar_t="الزراعة المائية", en_t="Hydroponics",
   ar_s="تعريف بالزراعة المائية كبديل عملي لإنتاج الغذاء في ظروف شح الأرض والمياه.",
   en_s="An introduction to hydroponics as a practical route to growing food where land and water are scarce."),
 dict(slug="rcoy-2023", shots=[("gallery/wesc-356895640195157.jpg", 'المؤتمر الإقليمي للشباب حول المناخ، القاهرة، نوفمبر ٢٠٢٣', 'Regional Conference of Youth on Climate, Cairo, November 2023'), ("gallery/wesc-356895680195153.jpg", 'المؤتمر الإقليمي للشباب حول المناخ، القاهرة، نوفمبر ٢٠٢٣', 'Regional Conference of Youth on Climate, Cairo, November 2023'), ("gallery/wesc-356895683528486.jpg", 'المؤتمر الإقليمي للشباب حول المناخ، القاهرة، نوفمبر ٢٠٢٣', 'Regional Conference of Youth on Climate, Cairo, November 2023'), ("gallery/wesc-361985219686199.jpg", 'المؤتمر الإقليمي للشباب حول المناخ، القاهرة، نوفمبر ٢٠٢٣', 'Regional Conference of Youth on Climate, Cairo, November 2023')], venue=('القاهرة، مصر', 'Cairo, Egypt'), date="2023-11-21", year=2023, area="climate", feature=False,
   ar_t="مؤتمر الشباب الإقليمي (RCOY)", en_t="Regional Conference of Youth (RCOY)",
   ar_s="مشاركة النادي في فعاليات مؤتمر الشباب الإقليمي.",
   en_s="The club took part in the Regional Conference of Youth."),
 dict(slug="climate-cafe-2023", shots=[("gallery/wesc-364584619426259.jpg", 'مقهى المناخ، قاعة SPACE، بورتسودان، ٣٠ نوفمبر ٢٠٢٣', 'Climate Café, SPACE hall, Port Sudan, 30 November 2023'), ("gallery/wesc-366053985945989.jpg", 'مقهى المناخ، قاعة SPACE، بورتسودان، ٣٠ نوفمبر ٢٠٢٣', 'Climate Café, SPACE hall, Port Sudan, 30 November 2023'), ("gallery/wesc-367320542486000.jpg", 'مقهى المناخ، قاعة SPACE، بورتسودان، ٣٠ نوفمبر ٢٠٢٣', 'Climate Café, SPACE hall, Port Sudan, 30 November 2023'), ("gallery/wesc-367320592485995.jpg", 'مقهى المناخ، قاعة SPACE، بورتسودان، ٣٠ نوفمبر ٢٠٢٣', 'Climate Café, SPACE hall, Port Sudan, 30 November 2023'), ("gallery/wesc-367320805819307.jpg", 'مقهى المناخ، قاعة SPACE، بورتسودان، ٣٠ نوفمبر ٢٠٢٣', 'Climate Café, SPACE hall, Port Sudan, 30 November 2023'), ("gallery/wesc-367320812485973.jpg", 'مقهى المناخ، قاعة SPACE، بورتسودان، ٣٠ نوفمبر ٢٠٢٣', 'Climate Café, SPACE hall, Port Sudan, 30 November 2023'), ("gallery/wesc-367320815819306.jpg", 'مقهى المناخ، قاعة SPACE، بورتسودان، ٣٠ نوفمبر ٢٠٢٣', 'Climate Café, SPACE hall, Port Sudan, 30 November 2023'), ("gallery/wesc-367320842485970.jpg", 'مقهى المناخ، قاعة SPACE، بورتسودان، ٣٠ نوفمبر ٢٠٢٣', 'Climate Café, SPACE hall, Port Sudan, 30 November 2023'), ("gallery/wesc-367320889152632.jpg", 'مقهى المناخ، قاعة SPACE، بورتسودان، ٣٠ نوفمبر ٢٠٢٣', 'Climate Café, SPACE hall, Port Sudan, 30 November 2023'), ("gallery/wesc-367320915819296.jpg", 'مقهى المناخ، قاعة SPACE، بورتسودان، ٣٠ نوفمبر ٢٠٢٣', 'Climate Café, SPACE hall, Port Sudan, 30 November 2023'), ("gallery/wesc-367320942485960.jpg", 'مقهى المناخ، قاعة SPACE، بورتسودان، ٣٠ نوفمبر ٢٠٢٣', 'Climate Café, SPACE hall, Port Sudan, 30 November 2023'), ("gallery/wesc-367320975819290.jpg", 'مقهى المناخ، قاعة SPACE، بورتسودان، ٣٠ نوفمبر ٢٠٢٣', 'Climate Café, SPACE hall, Port Sudan, 30 November 2023')], venue=('قاعة SPACE، بورتسودان', 'SPACE hall, Port Sudan'), body=[('في الثلاثين من نوفمبر ٢٠٢٣، وبعد سبعة أشهر من اندلاع الحرب ونزوح معظم أعضاء النادي من الخرطوم، اجتمع في قاعة SPACE ببورتسودان طلاب ومهنيون وأفراد من المجتمع للحديث عن المناخ. كان النادي قد فقد مقرّه ومدينته، وانعقدت الجلسة رغم ذلك.', 'On 30 November 2023, seven months into the war and after most of its members had been displaced from Khartoum, students, professionals and community members gathered at SPACE hall in Port Sudan to talk about climate. The club had lost its premises and its city. The session went ahead anyway.'), ('مقهى المناخ ليس محاضرة. هو صيغة حوارية تُدار في حلقة مفتوحة، يتحدث فيها الحاضرون عن أثر تغيّر المناخ على حياتهم هم، لا كموضوع علمي بعيد. أقيم المقهى ضمن يوم التفعيل العالمي الذي نظّمته منظمة Force of Nature، وكان واحداً من خمسين مقهى أُقيمت حول العالم في اليوم نفسه.', 'A Climate Café is not a lecture. It is a conversational format run as an open circle, where those present speak about how climate change touches their own lives rather than treating it as a distant scientific subject. The café was part of a Global Activation Day organised by Force of Nature, one of fifty held around the world that day.'), ('افتُتح اليوم بتعريف بالنادي قدّمه محمد موسى، تلته حلقة نقاش بعنوان «أثر الحروب على البيئة وتغيّر المناخ» أدارها محمد موسى أحمد وشارك فيها أنمار إبراهيم عبدالله، وآمال عبدالله نادر، وأفراح أحمد عبدالوهاب، ومصطفى إدريس عبدالمؤمن. ثم فُتح باب الأسئلة، وتوزّع الحاضرون على خمس مجموعات عمل بين القاعة الرئيسية وغرفة الورشة.', 'The day opened with an introduction to the club by Mohamed Musa, followed by a panel discussion titled “The effects of wars on the environment and climate change”, moderated by Mohamed Musa Ahmed with Anmar Ibrahim Abdalla, Amal Abdalla Nader, Afrah Ahmed Abdelwahab and Mustafa Idriss Abdelmoamen. Questions followed, and those present split into five working groups across the main hall and the workshop room.'), ('لم ينتهِ البرنامج عند ذلك. بعد يومين، في الثاني من ديسمبر، خرج الفريق إلى شواطئ بورتسودان في حملة نظافة بيئية استمرت خمس ساعات. وبالنسبة لنادٍ تأسس قبل عام ونصف داخل أسوار كلية، ثم فقد مدينته، كان انعقاد كل هذا هو الرسالة نفسها.', 'The programme did not end there. Two days later, on 2 December, the team went out to the beaches of Port Sudan for a five-hour environmental clean-up. For a club founded a year and a half earlier inside the walls of a college, and since displaced from its city, holding any of it was the point.')], date="2023-11-30", year=2023, area="climate", feature=True,
   ar_t="مقهى المناخ — يوم التفعيل العالمي", en_t="Climate Café — Global Activation Day",
   ar_s="استضاف النادي مقهى المناخ في قاعة SPACE ببورتسودان، واحداً من خمسين مقهى أُقيمت حول العالم في اليوم نفسه، بالتعاون مع منظمة Force of Nature.",
   en_s="The club hosted a Climate Café at SPACE hall in Port Sudan — one of fifty held worldwide that day, in collaboration with Force of Nature."),
 dict(slug="port-sudan-2023", venue=('بورتسودان، السودان', 'Port Sudan, Sudan'), body=[('في الثاني من ديسمبر ٢٠٢٣، بعد يومين من مقهى المناخ، خرج الفريق إلى شواطئ بورتسودان. خمس ساعات من التاسعة صباحاً حتى الثانية ظهراً في حملة نظافة بيئية، كانت اليوم الثاني والأخير من البرنامج.', "On 2 December 2023, two days after the Climate Café, the team went out to the beaches of Port Sudan. Five hours, nine in the morning until two in the afternoon, on an environmental clean-up — the second and final day of the programme."), ('ثمانية أشهر بعد أن أغلقت الحرب الجامعة وفرّقت الأعضاء، كان النادي لا يزال ينظّم عملاً ميدانياً — في مدينة أخرى، وبمن وصل إليها.', 'Eight months after the war closed the university and scattered the members, the club was still running field work — in a different city, with whoever had reached it.')], date="2023-12-02", year=2023, area="education", feature=True,
   ar_t="حملة نظافة شواطئ بورتسودان", en_t="The Port Sudan beach clean-up",
   ar_s="اليوم الثاني من برنامج مقهى المناخ: خمس ساعات من العمل الميداني على شواطئ بورتسودان.",
   en_s="The second day of the Climate Café programme: five hours of field work on the beaches of Port Sudan."),
 dict(slug="membership-2022", date="2022-07-27", year=2022, area="education", feature=False,
   ar_t="فتح باب العضوية", en_t="Membership opens",
   ar_s="أول دعوة مفتوحة للانضمام إلى النادي بعد شهرين من تأسيسه.",
   en_s="The first open call to join the club, two months after it was founded."),
 dict(slug="zuhair-2022", shots=[("gallery/wesc-215589997659056.jpg", 'نعي الأستاذ زهير عبدالله الطاهر', 'The notice for Ustaz Zuhair Abdullah Al-Tahir')], date="2022-08-20", year=2022, area="education", feature=False,
   ar_t="تحية إلى الأستاذ زهير عبدالله الطاهر", en_t="A tribute to Ustaz Zuhair Abdullah Al-Tahir",
   ar_s="تحية من النادي إلى الأستاذ زهير عبدالله الطاهر، قسم هندسة موارد المياه.",
   en_s="The club's tribute to Ustaz Zuhair Abdullah Al-Tahir of the Department of Water Resources Engineering."),
 dict(slug="rebuilding-2023", date="2023-11-27", year=2023, area="climate", feature=False,
   ar_t="ما بعد الحرب: إعادة البناء", en_t="After the war: rebuilding",
   ar_s="تأمّل نشره النادي في ما تحتاجه البنية التحتية للمياه والبيئة في السودان حين تتوقف الحرب.",
   en_s="A reflection published by the club on what Sudan's water and environmental infrastructure will need once the fighting stops.",
   body=[("الحديث عن إعادة البناء في نوفمبر ٢٠٢٣ كان سابقاً لأوانه بكل المقاييس. لكن البنية التحتية للمياه لا تُعاد في يوم، والتخطيط لها يبدأ قبل أن تصمت المدافع.",
          "Talking about rebuilding in November 2023 was premature by any measure. But water infrastructure is not rebuilt in a day, and planning for it starts before the guns stop.")]),
 dict(slug="cjn-mena-2024", body=[('في أبريل ٢٠٢٤ انضم النادي إلى شبكة العدالة المناخية للشرق الأوسط وشمال أفريقيا — أول عضوية إقليمية للنادي، وخطوة من كونه جمعية طلابية إلى كونه طرفاً في نقاش مناخي أوسع من حدود السودان.', "In April 2024 the club joined the Climate Justice Network for the Middle East and North Africa — its first regional membership, and a step from being a student society to being a participant in a climate conversation wider than Sudan's borders.")], date="2024-04-27", year=2024, area="climate", feature=True,
   ar_t="الانضمام إلى شبكة العدالة المناخية (CJN-MENA)",
   en_t="Joined the Climate Justice Network (CJN-MENA)",
   ar_s="انضم النادي إلى شبكة العدالة المناخية للشرق الأوسط وشمال أفريقيا.",
   en_s="The club joined the Climate Justice Network for the Middle East and North Africa."),
]

# Named by Mohamed but not yet verifiable from the archive. Each needs a real
# date and two or three true sentences before it goes live. Move an entry into
# ACTIVITIES to publish it.
PENDING = [
 dict(slug="engineering-day", date="", area="education",
   ar_t="يوم المهندس العالمي", en_t="World Engineering Day",
   need="التاريخ، شكل الاحتفال، عدد المشاركين / date, what was held, how many took part"),
 dict(slug="electrolysis-project", date="", area="climate",
   ar_t="مشروع إنتاج الهيدروجين والأكسجين", en_t="Hydrogen and oxygen production project",
   need="وصف الجهاز، من بناه، النتيجة / what the rig is, who built it, what came of it"),
 dict(slug="return-khartoum", date="", area="education",
   ar_t="العودة إلى الخرطوم", en_t="The return to Khartoum",
   need="تاريخ العودة، ما استُؤنف من نشاط / date of return, what activity resumed"),
 dict(slug="papers-2023", date="", area="education",
   ar_t="الأوراق البحثية المنشورة", en_t="Published papers",
   need="عناوين الأوراق وأسماء من قدّمها / paper titles and who presented them"),
]

DELEGATES = [
 dict(key="nasraldeen", shots=['geneva-1.jpg', 'geneva-2.jpg', 'geneva-3.jpg'], photo="nasraldeen.jpg",
   ar_n="نصرالدين محمد أحمد آدم", en_n="Nasr Aldeen Mohamed Ahmed Adam",
   ar_r="قسم الهندسة البيئية · طالب بكالوريوس", en_r="Environmental Engineering · undergraduate",
   ar_e="المؤتمر السادس للأطراف في اتفاقية ميناماتا بشأن الزئبق (COP-6)",
   en_e="Sixth Conference of the Parties to the Minamata Convention on Mercury (COP-6)",
   ar_p="جنيف، سويسرا · ٣–٧ نوفمبر ٢٠٢٥", en_p="Geneva, Switzerland · 3–7 November 2025",
   ar_c="ممثل الشباب والأطفال — دائرة أفريقيا والجنوب العالمي",
   en_c="Youth and children's representative — Africa and Global South constituency",
   ar_f="بتمويل من البنك الدولي", en_f="Funded by the World Bank",
   did=[("نقل أصوات الشباب والأطفال وأفكارهم إلى جلسات المؤتمر.",
         "Carried the voices and ideas of young people and children into the conference sessions."),
        ("شارك في صياغة إعلان الشباب والأطفال بشأن الزئبق، الذي اعتمدته سكرتارية الاتفاقية.",
         "Took part in drafting the Youth and Children's Declaration on Mercury, adopted by the Convention secretariat.")]),
 dict(key="sujood", shots=['mongolia-1.jpg', 'mongolia-2.jpg', 'mongolia-3.jpg'], photo="sujood.jpg",
   ar_n="سجود عوض الكريم عبدالله صديق", en_n="Sujood Awad Alkarim Abdullah Siddig",
   ar_r="قسم الهندسة البيئية · طالبة بكالوريوس", en_r="Environmental Engineering · undergraduate",
   ar_e="الدورة السابعة عشرة لمؤتمر الأطراف في اتفاقية الأمم المتحدة لمكافحة التصحر (UNCCD COP17)",
   en_e="Seventeenth Conference of the Parties to the UN Convention to Combat Desertification (UNCCD COP17)",
   ar_p="أولان باتور، منغوليا · ١٧–٢٨ أغسطس ٢٠٢٦", en_p="Ulaanbaatar, Mongolia · 17–28 August 2026",
   ar_c="ممثلة الشباب ضمن الوفد السوداني الرسمي",
   en_c="Youth representative within Sudan's official delegation",
   ar_f="بتمويل من Youth Negotiators Academy", en_f="Funded by the Youth Negotiators Academy",
   did=[("أسهمت في إعداد أوراق تفاوضية دعمت موقف السودان في مسارَي التمويل وبناء القدرات.",
         "Helped prepare negotiating papers supporting Sudan's position on the finance and capacity-building tracks."),
        ("مثّلت الشباب السوداني في جلسات رسمية وفعاليات جانبية، ونقلت صوتهم دولياً.",
         "Represented Sudanese youth in official sessions and side events, carrying their voice internationally."),
        ("تابعت نقاشات لجنة استعراض التنفيذ (CRIC) حول تمويل بناء القدرات.",
         "Followed the Committee for the Review of the Implementation (CRIC) discussions on capacity-building finance.")]),
 dict(key="omer", shots=['cairo-1.jpg', 'cairo-2.jpg', 'cairo-3.jpg'], photo="omer.jpg",
   ar_n="عمر محمد سالم محمد", en_n="Omer Mohamed Salim Mohamed",
   ar_r="قسم الهندسة البيئية", en_r="Environmental Engineering",
   ar_e="المؤتمر الإقليمي للشباب حول المناخ — الشرق الأوسط وشمال أفريقيا (RCOY MENA)",
   en_e="Regional Conference of Youth on Climate — Middle East and North Africa (RCOY MENA)",
   ar_p="القاهرة، مصر · نوفمبر ٢٠٢٣", en_p="Cairo, Egypt · November 2023",
   ar_c="مندوب ممثل للسودان", en_c="Delegate representing Sudan",
   ar_f="تمويل ذاتي", en_f="Self-funded",
   did=[("مثّل السودان وعرض التحديات المناخية التي تواجهه والمجتمعات المتأثرة بالنزاعات.",
         "Represented Sudan and set out the climate challenges it faces, and those facing conflict-affected communities."),
        ("أسهم في الحوار حول الاستدامة والتكيّف مع تغيّر المناخ.",
         "Contributed to the dialogue on sustainability and climate adaptation."),
        ("أبرز أهمية تمكين الشباب من المشاركة في صناعة الحلول.",
         "Made the case for enabling young people to take part in making the solutions.")]),
 dict(key="mohamed", shots=['addis-1.jpg', 'addis-2.jpg', 'addis-3.jpg'], photo="mohamed.jpg",
   ar_n="محمد آدم محمد إبراهيم", en_n="Mohamed Adam Mohamed Ibrahim",
   ar_r="قسم الهندسة البيئية · مؤسس مشارك للنادي", en_r="Environmental Engineering · co-founder of the club",
   ar_e="القمة التمهيدية لمنظمات المجتمع المدني حول موضوع الاتحاد الأفريقي لعام ٢٠٢٦ (ECOSOCC)",
   en_e="ECOSOCC Civil Society Pre-Summit on the 2026 African Union Theme of the Year",
   ar_p="أديس أبابا، إثيوبيا · ٩ فبراير ٢٠٢٦", en_p="Addis Ababa, Ethiopia · 9 February 2026",
   ar_c="ممثل الشباب ومنظمات المجتمع المدني السودانية",
   en_c="Representative of youth and Sudanese civil society organisations",
   ar_f="بتنظيم الاتحاد الأفريقي · ECOSOCC", en_f="Organised by the African Union · ECOSOCC",
   did=[("نقل تجربة السودان في توفير المياه للنازحين خلال الحرب عبر آبار تعمل بالطاقة الشمسية.",
         "Carried Sudan's experience of supplying water to displaced people during the war through solar-powered boreholes."),
        ("طرح صوت الشباب السوداني في نقاشات حوكمة المياه والإصحاح.",
         "Put the voice of Sudanese youth into the discussions on water and sanitation governance."),
        ("اقترح ربط موضوع الاتحاد الأفريقي لعام ٢٠٢٦ بأولويات إعادة إعمار السودان.",
         "Proposed tying the African Union's 2026 theme to Sudan's reconstruction priorities.")]),
]

ALSO = [("باكو، أذربيجان","Baku, Azerbaijan","مؤتمر الأطراف لاتفاقية المناخ COP29 · ٢٠٢٤","UN Climate Change Conference COP29 · 2024"),
        ("بيليم، البرازيل","Belém, Brazil","مؤتمر الأطراف لاتفاقية المناخ COP30 · ٢٠٢٥","UN Climate Change Conference COP30 · 2025"),
        ("كينيا","Kenya","مشاركة إقليمية","Regional participation")]

AR_MONTH = {1:"يناير",2:"فبراير",3:"مارس",4:"أبريل",5:"مايو",6:"يونيو",7:"يوليو",
            8:"أغسطس",9:"سبتمبر",10:"أكتوبر",11:"نوفمبر",12:"ديسمبر"}
EN_MONTH = {1:"January",2:"February",3:"March",4:"April",5:"May",6:"June",7:"July",
            8:"August",9:"September",10:"October",11:"November",12:"December"}
def fmt_date(iso):
    y,m,d = (int(x) for x in iso.split("-"))
    return f"{d} {AR_MONTH[m]} {y}", f"{d} {EN_MONTH[m]} {y}"

NAV = [("index.html","الرئيسية","Home"), ("about.html","من نحن","About"),
       ("focus.html","مجالات عملنا","Focus"), ("work.html","أعمالنا","Our work"),
       ("achievements.html","إنجازاتنا","Achievements"), ("gallery.html","الصور","Gallery"), ("partners.html","شركاؤنا","Partners"), ("governance.html","الحوكمة","Governance"),
       ("contact.html","تواصل","Contact")]

# ── shell ──────────────────────────────────────────────────────────────────
def page(slug, title_ar, title_en, body, desc_ar="", depth=0):
    r = "../" * depth
    nav = "".join(
        f'<a href="{r}{h}"{" aria-current=\"page\"" if h==slug else ""} '
        f'data-ar="{esc(a)}" data-en="{esc(e)}">{esc(a)}</a>' for h,a,e in NAV)
    foot_nav = "".join(
        f'<a href="{r}{h}" data-ar="{esc(a)}" data-en="{esc(e)}">{esc(a)}</a>' for h,a,e in NAV)
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title_ar)} — {esc(title_en)} | WESC</title>
<meta name="description" content="{esc(desc_ar)}">
<link rel="icon" href="{r}assets/brand/favicon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="{r}assets/brand/favicon-192.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@200;300;400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}assets/css/site.css">
</head>
<body>
<a class="skip" href="#main" data-ar="تخطَّ إلى المحتوى" data-en="Skip to content">تخطَّ إلى المحتوى</a>
<div id="splash" hidden><img src="{r}assets/brand/logo-mark.png" alt=""></div>
<a class="skip" href="#main" data-ar="تخطَّ إلى المحتوى" data-en="Skip to content">تخطَّ إلى المحتوى</a>

<header class="top">
  <div class="shell top-in">
    <a class="brand" href="{r}index.html">
      <img src="{r}assets/brand/emblem.png" alt="">
      <span class="brand-txt">
        <b data-ar="النادي العلمي للمياه والبيئة" data-en="Water &amp; Environment">النادي العلمي للمياه والبيئة</b>
        <span data-ar="Water &amp; Environment Scientific Club" data-en="Scientific Club">Water &amp; Environment Scientific Club</span>
      </span>
    </a>
    <button class="burger" id="burger" aria-expanded="false" aria-controls="nav" aria-label="القائمة">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 6h18M3 12h18M3 18h18"/></svg>
    </button>
    <nav class="nav" id="nav">{nav}</nav>
    <button class="lang" id="lang" type="button">English</button>
  </div>
</header>

<main id="main">
{body}
</main>
<button class="totop" id="totop" type="button" aria-label="Back to top" hidden>&#8593;</button>

<footer class="foot">
  <div class="shell foot-in">
    <div>
      <img src="{r}assets/brand/logo-light.png" alt="Water &amp; Environment Scientific Club">
      <nav>{foot_nav}</nav>
    </div>
    <div>
      <p data-ar="الخرطوم بحري، السودان" data-en="Khartoum North, Sudan">الخرطوم بحري، السودان</p>
      <p><a href="mailto:info@wesc-sudan.org">info@wesc-sudan.org</a></p>
      <p class="fine" data-ar="النص العربي هو النص المعتمد." data-en="The Arabic text is the operative version.">النص العربي هو النص المعتمد.</p>
    </div>
  </div>
</footer>
<script src="{r}assets/js/site.js"></script>
</body>
</html>"""

def phead(ar_t, en_t, ar_p, en_p, crumb_ar="الرئيسية", crumb_en="Home", r=""):
    return f"""<section class="phead"><div class="shell">
  <p class="crumb"><a href="{r}index.html" data-ar="{esc(crumb_ar)}" data-en="{esc(crumb_en)}">{esc(crumb_ar)}</a></p>
  {T(ar_t, en_t, "h1")}
  {T(ar_p, en_p)}
</div></section>"""

# ── pages ──────────────────────────────────────────────────────────────────
def home():
    feats = [a for a in ACTIVITIES if a["feature"]][-4:][::-1]
    rows = ""
    for a in feats:
        da, de = fmt_date(a["date"])
        rows += f"""<li><a class="item" href="work/{a['slug']}.html">
      <span class="when" data-ar="{esc(da)}" data-en="{esc(de)}">{esc(da)}</span>
      <span>{T(a['ar_t'], a['en_t'], 'h3')}{T(a['ar_s'], a['en_s'])}</span>
      <span class="tag t-{a['area']}" data-ar="{esc(AREAS[a['area']][0])}" data-en="{esc(AREAS[a['area']][1])}">{esc(AREAS[a['area']][0])}</span>
    </a></li>"""

    body = f"""
<section class="hero">
  <div class="hero-copy">
    <p class="kicker">
      <span data-ar="الخرطوم بحري، السودان" data-en="Khartoum North, Sudan">الخرطوم بحري، السودان</span>
      <span class="hair"></span><span data-ar="منذ ٢٠٢٢" data-en="Since 2022">منذ ٢٠٢٢</span>
    </p>
    <h1 data-ar="حين توقّفت محطات التنقية، لم نتوقّف." data-en="When the treatment plants stopped, we did not.">حين توقّفت محطات التنقية، لم نتوقّف.</h1>
    {T("نحن مهندسو مياه وبيئة شباب في السودان. بدأنا جمعية طلابية في جامعة السودان للعلوم والتكنولوجيا، وواصلنا العمل بعد الحرب — في الخرطوم ثم بورتسودان.",
       "We are young water and environmental engineers in Sudan. We began as a student society at Sudan University of Science and Technology, and kept working through the war — in Khartoum, then Port Sudan.",
       "p", "hero-sub")}
    <div class="cta">
      <a class="btn btn-pri" href="work.html" data-ar="أعمالنا" data-en="Our work">أعمالنا</a>
      <a class="btn btn-ghost" href="about.html" data-ar="من نحن" data-en="About us">من نحن</a>
    </div>
  </div>
  <figure class="hero-shot"><img src="assets/img/gallery/wesc-181348197749903.jpg" alt=""></figure>
</section>

<section class="strip"><div class="shell strip-in">
  <p class="strip-fig" dir="ltr">50</p>
  <div>
    {T("في ٣٠ نوفمبر ٢٠٢٣ استضفنا مقهى المناخ في بورتسودان — واحداً من خمسين مقهى أُقيمت حول العالم في اليوم نفسه.",
       "On 30 November 2023 we hosted a Climate Café in Port Sudan — one of fifty held around the world on the same day.", "p", "strip-txt")}
    {T("بالتعاون مع منظمة Force of Nature", "In collaboration with Force of Nature", "p", "strip-note")}
  </div>
</div></section>

<section class="band"><div class="shell">
  <div class="head2">{T("مجالات عملنا","What we work on","h2")}
    {T("بدأ النادي داخل الكلية، ويعمل اليوم مع المجتمع المحيط في ثلاثة مجالات.",
       "The club began inside the college and now works with the wider community across three areas.","p","lede")}</div>
  <ul class="areas">
    <li>{T("المناخ والطاقة المتجددة","Climate and renewable energy","h3")}
      {T("العمل المناخي الذي يقوده الشباب، وبدائل الطاقة العملية للمجتمعات التي تعيش بلا شبكة كهرباء موثوقة.",
         "Youth-led climate work, and practical energy alternatives for communities without a reliable grid.")}
      <a href="focus.html#climate" data-ar="اقرأ المزيد" data-en="Read more">اقرأ المزيد</a></li>
    <li>{T("التعليم والتدريب البيئي","Environmental education and training","h3")}
      {T("تدريب الطلاب لدخول سوق العمل، وورش عامة ترفع وعي المجتمع بقضايا المياه والبيئة.",
         "Training students for the job market, and public workshops on water and environmental issues.")}
      <a href="focus.html#education" data-ar="اقرأ المزيد" data-en="Read more">اقرأ المزيد</a></li>
    <li>{T("النفايات والتلوث","Waste and pollution","h3")}
      {T("معالجة النفايات الصلبة والبلاستيك وتلوث المياه كمشكلة صحة عامة، لا كقضية بيئية مجردة.",
         "Treating solid waste, plastics and water pollution as a public-health problem, not an abstract environmental one.")}
      <a href="focus.html#waste" data-ar="اقرأ المزيد" data-en="Read more">اقرأ المزيد</a></li>
  </ul>
</div></section>

<section class="band navy"><div class="shell">
  <div class="head2">{T("مختارات من أعمالنا","Selected work","h2")}
    {T("سجلّ موثّق بالتواريخ منذ ٢٠٢٢.","A dated record going back to 2022.","p","lede")}</div>
  <ul class="items">{rows}</ul>
  <p style="margin-top:2rem"><a class="btn btn-pri" href="work.html" data-ar="السجل الكامل" data-en="The full record">السجل الكامل</a></p>
</div></section>

<section class="band rule narrative"><div class="shell">
  <div class="head2">{T("ثلاث سنوات، وبلد توقّف مرتين","Three years, and a country that stopped twice","h2")}</div>
  <div class="prose narrow">
    {T("تأسس النادي في مايو ٢٠٢٢ كجمعية طلابية داخل كلية هندسة موارد المياه والهندسة البيئية. في سنته الأولى فعل ما تفعله الجمعيات الطلابية: برنامج تنويري، جمعية عمومية، أسبوع العلوم العربي، يوم للبحث العلمي.",
       "The club was founded in May 2022 as a student society inside the College of Water Resources and Environmental Engineering. In its first year it did what student societies do: an induction programme, a general assembly, Arab Science Week, a day for scientific research.")}
    {T("ثم بدأت الحرب في أبريل ٢٠٢٣. أُغلقت الجامعة. خرجت محطات التنقية عن الخدمة. نزح الأعضاء إلى مدن مختلفة، وبعضهم خارج البلاد.",
       "Then the war began in April 2023. The university closed. The treatment plants went out of service. Members were displaced to different cities, and some out of the country altogether.")}
    {T("ما حدث بعد ذلك هو ما نقيس أنفسنا به. لم يتوقف النادي. نشرنا إرشادات عملية لتنقية مياه الشرب بالمورينجا والبامية والصبار لمن لا تصلهم محطة. كتبنا عن تقاطع الحرب مع موسم الفيضانات. استضفنا مقهى المناخ في بورتسودان في نوفمبر ٢٠٢٣ بينما كانت المدينة تحت الحرب. وحين تفرّقنا، اجتمع من وصل منّا إلى بورتسودان وواصل العمل من هناك.",
       "What happened next is what we measure ourselves by. The club did not stop. We published practical guidance on purifying drinking water with Moringa, okra and cactus for people no treatment plant reaches. We wrote about the war colliding with the flood season. And when we scattered, those of us who reached Port Sudan regrouped there: we hosted a Climate Café in the city in November 2023 and carried on working from it.")}
    {T("في أبريل ٢٠٢٤ انضممنا إلى شبكة العدالة المناخية للشرق الأوسط وشمال أفريقيا. وقد عدنا منذ ذلك الحين إلى الخرطوم.",
       "In April 2024 we joined the Climate Justice Network for the Middle East and North Africa. We have since returned to Khartoum.")}
    {T("نحن اليوم أصغر مما كنا، ونعمل ببنية مزدوجة: فرع طلابي معترف به داخل الكلية، وذراع مجتمعي يعمل خارج أسوار الجامعة. النادي تقوده نساء.",
       "We are smaller than we were, and we work through a dual structure: a recognised student chapter inside the college, and a community arm that operates beyond the university walls. The club is women-led.")}
  </div>
  <p style="margin-top:2.4rem"><a class="btn btn-blue" href="governance.html" data-ar="كيف ننتظم" data-en="How we are governed">كيف ننتظم</a>
  <a class="btn btn-ghost" href="gallery.html" data-ar="الصور" data-en="Photographs">الصور</a></p>
</div></section>
"""
    return page("index.html", "النادي العلمي للمياه والبيئة", "Water & Environment Scientific Club", body,
                "منظمة شبابية تقودها نساء في الخرطوم بحري، السودان — المناخ والمياه والتلوث.")

def about():
    body = phead("من نحن","About us",
      "جمعية علمية طلابية تأسست في ٥ مايو ٢٠٢٢، وأصبحت منظمة شبابية تعمل مع مجتمعها.",
      "A student scientific association founded on 5 May 2022 that became a youth organisation working with its community.") + f"""
<section class="band"><div class="shell split">
  <div>
    <div class="head2">{T("البداية داخل الكلية","It began inside the college","h2")}</div>
    {T("تأسس النادي في ٥ مايو ٢٠٢٢ على يد محمد موسى، ليجمع طلاب كلية هندسة موارد المياه والهندسة البيئية بجامعة السودان للعلوم والتكنولوجيا، ويوفر لهم التدريب والتأهيل اللازمين لدخول سوق العمل.",
       "The club was founded on 5 May 2022 by Mohamed Musa to bring together students of the College of Water Resources Engineering and Environmental Engineering at Sudan University of Science and Technology, and to give them the training and preparation they need to enter the job market.")}
    <p style="height:1rem"></p>
    {T("في عامه الأول أقام النادي برنامجاً تنويرياً لطلاب المستوى الأول، وعقد أول جمعية عمومية، وأنتج سلسلة Point of View، وشارك في أسبوع العلوم العربي، ثم نظّم يوماً للبحث العلمي في مارس ٢٠٢٣.",
       "In its first year the club ran an induction programme for first-year students, held its first general assembly, produced the Point of View series, took part in Arab Science Week, and organised a scientific research day in March 2023.")}
  </div>
  <figure class="shot"><img src="assets/img/workshop-discussion.jpg" alt="" loading="lazy"></figure>
</div></section>

<section class="band navy"><div class="shell">
  <div class="head2">{T("ثم جاءت الحرب","Then came the war","h2")}
  {T("في أبريل ٢٠٢٣ توقفت الجامعة، وخرجت معظم محطات التنقية عن الخدمة، ونزح الناس إلى مناطق بلا بنية تحتية للمياه. تحوّل النادي من جمعية داخل الحرم الجامعي إلى مجموعة مهندسين ينشرون إرشادات عملية لمن لا تصله مياه معالجة.",
     "In April 2023 the university stopped, most treatment plants went out of service, and people were displaced to areas with no water infrastructure. The club changed from a campus society into a group of engineers publishing practical guidance for people with no treated water.","p","lede")}</div>
  <dl class="facts">
    <div><dt data-ar="يوليو ٢٠٢٣" data-en="July 2023">يوليو ٢٠٢٣</dt>
      <dd data-ar="إرشادات تنقية مياه الشرب ببذور المورينجا، والبامية والصبار والحلبة." data-en="Guidance on purifying drinking water with Moringa seeds, okra, cactus and fenugreek.">إرشادات تنقية مياه الشرب ببذور المورينجا، والبامية والصبار والحلبة.</dd></div>
    <div><dt data-ar="أغسطس ٢٠٢٣" data-en="August 2023">أغسطس ٢٠٢٣</dt>
      <dd data-ar="سلسلة عن الكارثة المزدوجة — الحرب وموسم الأمطار — والمخاطر الصحية للفيضانات." data-en="A series on the double disaster — war and the rainy season — and the health risks of flooding.">سلسلة عن الكارثة المزدوجة — الحرب وموسم الأمطار — والمخاطر الصحية للفيضانات.</dd></div>
    <div><dt data-ar="نوفمبر ٢٠٢٣" data-en="November 2023">نوفمبر ٢٠٢٣</dt>
      <dd data-ar="مقهى المناخ في بورتسودان، ضمن خمسين مقهى حول العالم في اليوم نفسه." data-en="A Climate Café in Port Sudan, among fifty worldwide on the same day.">مقهى المناخ في بورتسودان، ضمن خمسين مقهى حول العالم في اليوم نفسه.</dd></div>
    <div><dt data-ar="ديسمبر ٢٠٢٣" data-en="December 2023">ديسمبر ٢٠٢٣</dt>
      <dd data-ar="لقاء شباب في بورتسودان بعد النزوح — العمل لم يتوقف." data-en="A youth gathering in Port Sudan after displacement — the work did not stop.">لقاء شباب في بورتسودان بعد النزوح — العمل لم يتوقف.</dd></div>
  </dl>
</div></section>

<section class="band"><div class="shell">
  <div class="head2">{T("رؤيتنا ورسالتنا","Vision and mission","h2")}</div>
  <dl class="facts">
    <div><dt data-ar="رؤيتنا" data-en="Vision">رؤيتنا</dt>
      <dd data-ar="تدريب مهندسي موارد مياه وهندسة بيئية مؤهلين يساعدون في بناء مستقبل السودان والعالم." data-en="To train qualified water resources and environmental engineers who help build the future of Sudan and the world.">تدريب مهندسي موارد مياه وهندسة بيئية مؤهلين يساعدون في بناء مستقبل السودان والعالم.</dd></div>
    <div><dt data-ar="رسالتنا" data-en="Mission">رسالتنا</dt>
      <dd data-ar="تعريف المجتمع بكلية هندسة المياه والبيئة، وتدريب الطلاب وتأهيلهم، ورفع وعي المجتمع بقضايا البيئة والمناخ، والتعاون مع الجهات العاملة في هذا المجال." data-en="Introducing the College of Water and Environmental Engineering to the public, training and preparing students, raising community awareness of environmental and climate issues, and working with organisations active in the field.">تعريف المجتمع بكلية هندسة المياه والبيئة، وتدريب الطلاب وتأهيلهم، ورفع وعي المجتمع بقضايا البيئة والمناخ، والتعاون مع الجهات العاملة في هذا المجال.</dd></div>
  </dl>
  {NOTE_ON}<p class="note" style="margin-top:1.6rem" data-ar="‹ تُحدَّث الرؤية والرسالة من الدستور عند اعتماده ›" data-en="‹ Vision and mission to be updated from the constitution once adopted ›">‹ تُحدَّث الرؤية والرسالة من الدستور عند اعتماده ›</p>{NOTE_OFF}
</div></section>
"""
    return page("about.html","من نحن","About us", body)

def focus():
    blocks = [
      ("climate","المناخ والطاقة المتجددة","Climate and renewable energy",
       "نعمل على العمل المناخي الذي يقوده الشباب، وعلى بدائل الطاقة العملية للمجتمعات التي تعيش بلا شبكة كهرباء موثوقة. يشمل ذلك المشاركة في المنصات الإقليمية والدولية — مؤتمر الشباب الإقليمي، شبكة العدالة المناخية للشرق الأوسط وشمال أفريقيا — ونقل ما يُناقَش هناك إلى سياق سوداني.",
       "We work on youth-led climate action and on practical energy alternatives for communities living without a reliable grid. That includes taking part in regional and international platforms — the Regional Conference of Youth, the Climate Justice Network for the Middle East and North Africa — and translating what is discussed there into a Sudanese context.",
       "workshop-discussion.jpg"),
      ("education","التعليم والتدريب البيئي","Environmental education and training",
       "تأسس النادي لتدريب الطلاب وتأهيلهم لدخول سوق العمل، وما زال هذا جوهر عمله: برامج تنويرية، وأيام بحث علمي، ومحاضرات مفتوحة، وسلاسل محتوى. بعد الحرب امتد هذا العمل إلى خارج الحرم الجامعي، إلى من يحتاج المعرفة العملية الآن.",
       "The club was founded to train students and prepare them for work, and that remains its core: induction programmes, research days, open lectures and content series. Since the war this has reached beyond the campus, to people who need practical knowledge now.",
       "certificates.jpg"),
      ("waste","النفايات والتلوث","Waste and pollution",
       "نتعامل مع النفايات الصلبة والبلاستيك وتلوث المياه كمشكلة صحة عامة. في ظروف الحرب والفيضانات، الفارق بين مياه نظيفة ومياه ملوثة هو الفارق بين الصحة والمرض — ولهذا نشرنا إرشادات تنقية عملية ومخاطر الفيضانات الصحية.",
       "We treat solid waste, plastics and water pollution as a public-health problem. Under war and flooding, the difference between clean and contaminated water is the difference between health and illness — which is why we published practical purification guidance and flood health risks.",
       "community-session.jpg"),
    ]
    out = phead("مجالات عملنا","What we work on",
      "ثلاثة مجالات، كلها مرتبطة بالمياه والصحة العامة في السودان.",
      "Three areas, all tied to water and public health in Sudan.")
    for i,(aid, ar_t, en_t, ar_b, en_b, img) in enumerate(blocks):
        items = [a for a in ACTIVITIES if a["area"]==aid]
        rows = ""
        for a in sorted(items, key=lambda x:x["date"], reverse=True)[:4]:
            da,de = fmt_date(a["date"])
            rows += f"""<li><a class="item" href="work/{a['slug']}.html">
              <span class="when" data-ar="{esc(da)}" data-en="{esc(de)}">{esc(da)}</span>
              <span>{T(a['ar_t'],a['en_t'],'h3')}</span></a></li>"""
        cls = "band navy" if i==1 else ("band" if i==0 else "band rule")
        flip = " flip" if i==1 else ""
        out += f"""<section class="{cls}" id="{aid}"><div class="shell split{flip}">
          <figure class="shot"><img src="assets/img/{img}" alt="" loading="lazy"></figure>
          <div><div class="head2">{T(ar_t,en_t,"h2")}{T(ar_b,en_b,"p","lede")}</div>
            <ul class="items">{rows}</ul></div>
        </div></section>"""
    return page("focus.html","مجالات عملنا","What we work on", out)

NOTE_GAP = ('{NOTE_ON}<p class="note" data-ar="‹ ما بعد ٢٠٢٤ — يُضاف هنا ›" '
            'data-en="‹ From 2024 onward — to be added here ›">‹ ما بعد ٢٠٢٤ — يُضاف هنا ›</p>{NOTE_OFF}'
            if DRAFT_NOTES else '')

def work():
    by_year = {}
    for a in sorted(ACTIVITIES, key=lambda x:x["date"], reverse=True):
        by_year.setdefault(a["year"], []).append(a)
    sections = ""
    for y in sorted(by_year, reverse=True):
        rows = ""
        for a in by_year[y]:
            da,de = fmt_date(a["date"])
            rows += f"""<li data-area="{a['area']}"><a class="item" href="work/{a['slug']}.html">
              <span class="when" data-ar="{esc(da)}" data-en="{esc(de)}">{esc(da)}</span>
              <span>{T(a['ar_t'],a['en_t'],'h3')}{T(a['ar_s'],a['en_s'])}</span>
              <span class="tag t-{a['area']}" data-ar="{esc(AREAS[a['area']][0])}" data-en="{esc(AREAS[a['area']][1])}">{esc(AREAS[a['area']][0])}</span>
            </a></li>"""
        n = len(by_year[y])
        sections += f"""<div class="yearhead"><b dir="ltr">{y}</b>
          <span data-ar="{n} نشاط" data-en="{n} activities">{n} نشاط</span></div>
          <ul class="items">{rows}</ul>"""
    fb = ('<div class="filters">'
          '<button aria-pressed="true" data-filter="all" data-ar="الكل" data-en="All">الكل</button>'
          + "".join(f'<button aria-pressed="false" data-filter="{k}" data-ar="{esc(v[0])}" data-en="{esc(v[1])}">{esc(v[0])}</button>'
                    for k,v in AREAS.items()) + "</div>")
    body = phead("أعمالنا","Our work",
      "كل ما قام به النادي منذ تأسيسه، بالتواريخ. ما بعد أبريل ٢٠٢٤ قيد الإضافة.",
      "Everything the club has done since it was founded, with dates. Entries after April 2024 are still being added.") + f"""
<section class="band"><div class="shell">{fb}{sections}
  {NOTE_ON}<p class="note" style="margin-top:2.4rem" data-ar="‹ أنشطة ما بعد أبريل ٢٠٢٤ تُضاف هنا ›" data-en="‹ Activities after April 2024 will be added here ›">‹ أنشطة ما بعد أبريل ٢٠٢٤ تُضاف هنا ›</p>{NOTE_OFF}
</div></section>"""
    return page("work.html","أعمالنا","Our work", body)

def activity_page(a):
    da, de = fmt_date(a["date"])
    shots = ""
    for img, cap_ar, cap_en in a.get("shots", [])[:12]:
        shots += f"""<figure class="shot"><img src="../assets/img/{img}" alt="" loading="lazy">{T(cap_ar, cap_en, "figcaption")}</figure>"""
    allshots = a.get("shots", [])
    extra = len(allshots) - 12
    more = (T(f"و{extra} صورة أخرى من هذا النشاط في الأرشيف المصوّر",
              f"and {extra} more photographs from this activity in the archive", "p", "more-shots")
            if extra > 0 else "")
    gallery = (f'<div class="gallery">{shots}</div>'
               + (f'<p class="more-link"><a href="../gallery.html">{more}</a></p>' if more else "")) if shots else ""
    venue = ('<span class="hair"></span>' + T(a["venue"][0], a["venue"][1], "span")) if a.get("venue") else ""
    paras = "".join(T(ar, en) for ar, en in a.get("body", []))
    video = ""
    for vid in a.get("videos", []):
        video += (f'<figure class="vid"><div class="vid-frame">'
                  f'<iframe src="{vid["src"]}" title="{esc(vid.get("en",""))}" loading="lazy" '
                  f'allowfullscreen frameborder="0"></iframe></div>'
                  + T(vid.get("ar",""), vid.get("en",""), "figcaption") + '</figure>')
    video = f'<div class="vids">{video}</div>' if video else ""
    papers = ""
    for ar_t, en_t, ar_w, en_w in a.get("papers", []):
        papers += "<li>" + T(ar_t, en_t, "h3") + T(ar_w, en_w, "p", "by") + "</li>"
    papers = ('<div class="papers"><div class="head2">'
              + T("الأوراق المقدَّمة", "The papers presented", "h2")
              + '</div><ol class="paperlist">' + papers + "</ol></div>") if papers else ""
    order = sorted(ACTIVITIES, key=lambda x: x["date"])
    k = [x["slug"] for x in order].index(a["slug"])
    def plink(x, dir_ar, dir_en, cls):
        if not x: return ""
        return (f'<a class="pg {cls}" href="{x["slug"]}.html">'
                f'<span class="pg-d" data-ar="{esc(dir_ar)}" data-en="{esc(dir_en)}">{esc(dir_ar)}</span>'
                + T(x["ar_t"], x["en_t"], "span", "pg-t") + "</a>")
    prev_l = plink(order[k-1] if k > 0 else None, "النشاط السابق", "Previous", "pg-prev")
    next_l = plink(order[k+1] if k < len(order)-1 else None, "النشاط التالي", "Next", "pg-next")
    rel = [x for x in ACTIVITIES if x["area"]==a["area"] and x["slug"]!=a["slug"]][:3]
    rows = ""
    for x in rel:
        xa,xe = fmt_date(x["date"])
        rows += f"""<li><a class="item" href="{x['slug']}.html">
          <span class="when" data-ar="{esc(xa)}" data-en="{esc(xe)}">{esc(xa)}</span>
          <span>{T(x['ar_t'],x['en_t'],'h3')}</span></a></li>"""
    body = f"""<section class="phead"><div class="shell">
  <p class="crumb"><a href="../work.html" data-ar="أعمالنا" data-en="Our work">أعمالنا</a></p>
  {T(a['ar_t'], a['en_t'], 'h1')}
  <p class="crumb" style="margin:1rem 0 0">
    <span data-ar="{esc(da)}" data-en="{esc(de)}">{esc(da)}</span>
    <span class="hair"></span>
    <span data-ar="{esc(AREAS[a['area']][0])}" data-en="{esc(AREAS[a['area']][1])}">{esc(AREAS[a['area']][0])}</span>{venue}</p>
</div></section>
<section class="band"><div class="shell">
  <div class="prose">{T(a['ar_s'], a['en_s'], 'p', 'lede')}{paras}</div>
  {gallery}
  {papers}
  {video}
</div></section>
<section class="band navy"><div class="shell">
  <div class="head2">{T("من المجال نفسه","From the same area","h2")}</div>
  <ul class="items">{rows}</ul>
</div></section>
<nav class="pager"><div class="shell pager-in">{prev_l}{next_l}</div></nav>"""
    return page("work.html", a["ar_t"], a["en_t"], body, depth=1)

def gallery():
    """Every photo in assets/img/gallery plus the per-activity shots.
    Drop files into public/assets/img/gallery/ and they appear here.
    Optional captions: a file captions.txt with lines  filename|Arabic|English"""
    gdir = OUT / "assets" / "img" / "gallery"
    caps = {}
    cf = gdir / "captions.txt"
    if cf.exists():
        for line in cf.read_text(encoding="utf-8").splitlines():
            parts = [x.strip() for x in line.split("|")]
            if len(parts) >= 3 and parts[0]:
                caps[parts[0]] = (parts[1], parts[2])
    tiles, n = "", 0
    if gdir.exists():
        for f in sorted(gdir.iterdir()):
            if f.suffix.lower() not in (".jpg", ".jpeg", ".png", ".webp"):
                continue
            ar, en = caps.get(f.name, ("", ""))
            n += 1
            tiles += (f'<figure class="gt"><button class="gt-b" type="button" '
                      f'data-full="assets/img/gallery/{f.name}" '
                      f'data-cap-ar="{esc(ar)}" data-cap-en="{esc(en)}">'
                      f'<img src="assets/img/gallery/{f.name}" alt="{esc(en)}" loading="lazy"></button>'
                      + (T(ar, en, "figcaption") if ar or en else "") + "</figure>")
    inner = (f'<div class="gwall">{tiles}</div>' if n else
             T("لم تُرفع الصور بعد.", "No photographs have been uploaded yet.", "p", "lede"))
    body = phead("الصور", "Photographs",
      "سجلّ مصوّر لعمل النادي منذ ٢٠٢٢.",
      "A photographic record of the club's work since 2022.") + f"""
<section class="band"><div class="shell">{inner}</div></section>
<div class="lb" id="lb" hidden><button class="lb-x" id="lbx" aria-label="Close">&times;</button>
  <figure><img id="lbi" src="" alt=""><figcaption id="lbc"></figcaption></figure></div>"""
    return page("gallery.html", "الصور", "Photographs", body)

def achievements():
    cards = ""
    for d in DELEGATES:
        shots = "".join(
            f'<figure class="dshot"><img src="assets/img/people/{x}" alt="" loading="lazy"></figure>'
            for x in d["shots"])
        did = "".join("<li>" + T(a, e) + "</li>" for a, e in d["did"])
        cards += f"""<article class="dcard" id="{d['key']}">
          <div class="dhead">
            <figure class="dportrait"><img src="assets/img/people/{d['photo']}" alt="{esc(d['en_n'])}" loading="lazy"></figure>
            <div>
              {T(d['ar_n'], d['en_n'], 'h3')}
              {T(d['ar_r'], d['en_r'], 'p', 'drole')}
            </div>
          </div>
          <div class="dbody">
            {T(d['ar_e'], d['en_e'], 'h4')}
            <dl class="dmeta">
              <div><dt data-ar="المكان والتاريخ" data-en="Place and date">المكان والتاريخ</dt>{T(d['ar_p'], d['en_p'], 'dd')}</div>
              <div><dt data-ar="صفة المشاركة" data-en="Capacity">صفة المشاركة</dt>{T(d['ar_c'], d['en_c'], 'dd')}</div>
              <div><dt data-ar="الجهة" data-en="Supported by">الجهة</dt>{T(d['ar_f'], d['en_f'], 'dd')}</div>
            </dl>
            <div class="dshots">{shots}</div>
            <p class="dlabel" data-ar="ماذا قدّم" data-en="What they contributed">ماذا قدّم</p>
            <ul class="ddid">{did}</ul>
          </div>
        </article>"""
    also = "".join(
        f"<li>{T(a_p, e_p, 'h3')}{T(a_e, e_e)}</li>" for a_p, e_p, a_e, e_e in ALSO)
    body = phead("إنجازات أعضائنا", "Our members' achievements",
      "سبع دول، أربع قارات، صوتٌ واحد.",
      "Seven countries, four continents, one voice.") + f"""
<section class="band"><div class="shell">
  <div class="prose narrow">
    {T("خلال سنوات الحرب حمل أعضاء النادي قضايا المياه والبيئة في السودان إلى منصّات إقليمية ودولية في أفريقيا وأوروبا وآسيا وأمريكا الجنوبية. لم تكن هذه المشاركات صدفة — هي ثمرة تعليم هندسي ميداني، وإصرار على البقاء في قلب هذه القضايا رغم الحرب.",
       "Through the war years, members of the club carried Sudan's water and environmental questions to regional and international platforms across Africa, Europe, Asia and South America. These were not accidents. They are the product of field-based engineering education and a refusal to leave these questions alone while the country was at war.", "p", "lede")}
  </div>
  <div class="dgrid">{cards}</div>
  <div class="head2" style="margin-top:4rem">{T("مشاركات أخرى لأعضاء النادي","Other participations by club members","h2")}</div>
  <ul class="areas">{also}</ul>
</div></section>"""
    return page("achievements.html", "إنجازات أعضائنا", "Our members' achievements", body,
                "أعضاء النادي في محافل المياه والمناخ والبيئة الدولية، ٢٠٢٣–٢٠٢٦.")

def partners():
    P = [("cjn-mena", "عضوية","Membership",
          "شبكة العدالة المناخية للشرق الأوسط وشمال أفريقيا","Climate Justice Network for the MENA region",
          "انضم النادي إلى الشبكة في أبريل ٢٠٢٤، ليصبح جزءاً من تحالف إقليمي يضم منظمات شبابية من المنطقة العربية وشمال أفريقيا.",
          "The club joined the network in April 2024, becoming part of a regional alliance of youth organisations across the Arab world and North Africa."),
         ("force-of-nature", "شريك منفّذ","Delivery partner",
          "Force of Nature","Force of Nature",
          "منظمة شبابية بريطانية تعمل على تقاطع المناخ والصحة النفسية. أقيم مقهى المناخ في بورتسودان بنوفمبر ٢٠٢٣ بالتعاون معها، ضمن يوم التفعيل العالمي الذي شمل خمسين مقهى حول العالم.",
          "A UK youth organisation working at the intersection of climate and mental health. The November 2023 Climate Café in Port Sudan was held with them as part of a Global Activation Day spanning fifty cafés worldwide."),
         ("sust", "الجهة المضيفة","Host institution",
          "جامعة السودان للعلوم والتكنولوجيا — كلية هندسة موارد المياه والهندسة البيئية",
          "Sudan University of Science and Technology — College of Water Resources and Environmental Engineering",
          "الكلية التي تأسس فيها النادي في مايو ٢٠٢٢، ويعمل بداخلها كفرع طلابي معترف به.",
          "The college where the club was founded in May 2022 and where it operates as a recognised student chapter.")]
    cards = ""
    for key, role_ar, role_en, n_ar, n_en, d_ar, d_en in P:
        logo = OUT / "assets" / "img" / "partners" / f"{key}.png"
        if logo.exists():
            mark = f'<div class="plogo"><img src="assets/img/partners/{key}.png" alt="{esc(n_en)}" loading="lazy"></div>'
        else:
            mark = '<div class="plogo plogo-empty" aria-hidden="true"><span></span></div>'
        cards += f"""<li>
          {mark}
          {T(role_ar, role_en, "p", "role")}
          {T(n_ar, n_en, "h3")}
          {T(d_ar, d_en)}
        </li>"""
    body = phead("شركاؤنا","Partners",
      "الجهات التي نعمل معها، وما يربطنا بكل منها.",
      "The organisations we work with, and what each relationship is.") + f"""
<section class="band"><div class="shell"><ul class="partners">{cards}</ul></div></section>"""
    return page("partners.html","شركاؤنا","Partners", body)

def governance():
    docs = [("الدستور","Constitution","الوثيقة التأسيسية للنادي","The club's founding document","قيد الإعداد","In preparation"),
            ("السياسات","Policies","حماية، مالية، وحوكمة","Safeguarding, finance and governance","قيد الإعداد","In preparation"),
            ("الخطة الاستراتيجية","Strategic plan","أولويات النادي وأهدافه","The club's priorities and goals","قيد الإعداد","In preparation")]
    rows = ""
    for a,e,sa,se,st_a,st_e in docs:
        rows += f"""<li><div><b data-ar="{esc(a)}" data-en="{esc(e)}">{esc(a)}</b>
          <small data-ar="{esc(sa)}" data-en="{esc(se)}">{esc(sa)}</small></div>
          <span class="state" data-ar="{esc(st_a)}" data-en="{esc(st_e)}">{esc(st_a)}</span></li>"""
    body = phead("الحوكمة","Governance",
      "نذكر وضعنا صراحةً، لأن الشفافية أسهل من التفسير لاحقاً.",
      "We state our position openly, because transparency is easier than explaining later.") + f"""
<section class="band"><div class="shell">
  <dl class="facts">
    <div><dt data-ar="البنية" data-en="Structure">البنية</dt>
      <dd data-ar="فرع جامعي معترف به داخل كلية هندسة المياه والبيئة، إلى جانب ذراع مجتمعي يعمل ويجمع التمويل خارج أسوار الجامعة." data-en="A faculty-recognised chapter inside the College of Water and Environmental Engineering, alongside a community arm that works and raises funds beyond the university walls.">فرع جامعي معترف به داخل كلية هندسة المياه والبيئة، إلى جانب ذراع مجتمعي يعمل ويجمع التمويل خارج أسوار الجامعة.</dd></div>
    <div><dt data-ar="القيادة" data-en="Leadership">القيادة</dt>
      <dd data-ar="النادي تقوده نساء. يتراوح عدد النشطين حالياً بين ٥ و١٥ عضواً." data-en="The club is women-led. Between 5 and 15 members are currently active.">النادي تقوده نساء. يتراوح عدد النشطين حالياً بين ٥ و١٥ عضواً.</dd></div>
    <div><dt data-ar="التسجيل" data-en="Registration">التسجيل</dt>
      <dd data-ar="النادي غير مسجّل رسمياً حتى الآن. توجد منظمة سودانية مسجّلة وافقت على أن تكون الجهة الحاملة للميزانية عند الحصول على تمويل." data-en="The club is not yet formally registered. A registered Sudanese NGO has agreed to act as budget holder should funding be awarded.">النادي غير مسجّل رسمياً حتى الآن. توجد منظمة سودانية مسجّلة وافقت على أن تكون الجهة الحاملة للميزانية عند الحصول على تمويل.</dd></div>
    <div><dt data-ar="اللغة" data-en="Language">اللغة</dt>
      <dd data-ar="وثائق النادي ثنائية اللغة، والنص العربي هو النص المعتمد." data-en="The club's documents are bilingual; the Arabic text is the operative version.">وثائق النادي ثنائية اللغة، والنص العربي هو النص المعتمد.</dd></div>
  </dl>
</div></section>
<section class="band navy"><div class="shell">
  <div class="head2">{T("الوثائق","Documents","h2")}
  {T("تُنشر هنا بالعربية والإنجليزية فور اعتمادها.","Published here in Arabic and English as soon as they are adopted.","p","lede")}</div>
  <ul class="docs">{rows}</ul>
</div></section>
<section class="band rule"><div class="shell">
  <div class="head2">{T("الفريق","The team","h2")}</div>
  {NOTE_ON}<p class="note" data-ar="‹ أسماء القيادة وأدوارهنّ وصورهنّ — تُنشر بموافقتهنّ ›" data-en="‹ Leadership names, roles and photographs — published with their consent ›">‹ أسماء القيادة وأدوارهنّ وصورهنّ — تُنشر بموافقتهنّ ›</p>{NOTE_OFF}
</div></section>"""
    return page("governance.html","الحوكمة","Governance", body)

def contact():
    body = phead("تواصل معنا","Get in touch",
      "للشراكات، أو الانضمام، أو أي سؤال عن عملنا.",
      "For partnerships, to join, or any question about our work.") + f"""
<section class="band navy"><div class="shell"><div class="contact">
  <div>{T("البريد","Email","h3")}<p><a href="mailto:info@wesc-sudan.org">info@wesc-sudan.org</a></p></div>
  <div>{T("الهاتف","Phone","h3")}<p><a href="tel:+249999069922" dir="ltr">099 906 9922</a></p></div>
  <div>{T("الموقع","Location","h3")}{T("الخرطوم بحري، السودان","Khartoum North, Sudan")}</div>
  <div>{T("على الشبكات","Elsewhere","h3")}<p class="links">
    <a href="https://www.facebook.com/WESC.SUST" rel="noopener">Facebook</a>
    <a href="https://www.linkedin.com/company/wesc-sust/" rel="noopener">LinkedIn</a></p></div>
</div></div></section>
<section class="band"><div class="shell">
  <div class="head2">{T("هل تريد الانضمام؟","Want to join?","h2")}
  {T("النادي مفتوح لطلاب الكلية ولمن يعمل على قضايا المياه والبيئة في السودان. راسلنا وأخبرنا بما تودّ العمل عليه.",
     "The club is open to students of the college and to anyone working on water and environmental issues in Sudan. Write to us and tell us what you would like to work on.","p","lede")}</div>
  <a class="btn btn-blue" href="mailto:info@wesc-sudan.org" data-ar="راسلنا" data-en="Email us">راسلنا</a>
</div></section>"""
    return page("contact.html","تواصل معنا","Get in touch", body)

# ── emit ───────────────────────────────────────────────────────────────────
NOTE_ON  = "" if DRAFT_NOTES else "<!--"
NOTE_OFF = "" if DRAFT_NOTES else "-->"

def main():
    (OUT/"work").mkdir(parents=True, exist_ok=True)
    files = {"index.html": home(), "about.html": about(), "focus.html": focus(),
             "work.html": work(), "achievements.html": achievements(), "gallery.html": gallery(), "partners.html": partners(),
             "governance.html": governance(), "contact.html": contact()}
    for a in ACTIVITIES:
        files[f"work/{a['slug']}.html"] = activity_page(a)
    for name, content in files.items():
        p = OUT/name; p.write_text(content, encoding="utf-8")
    print(f"built {len(files)} pages into {OUT}")
    for n in sorted(files): print("  ", n)

if __name__ == "__main__":
    main()

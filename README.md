# Adaptive Open-Ended Examiner (AOE-AZ)

Müəllim bir suala verilən 16 cavabdan yalnız üçünü yenidən yoxlaya bilirsə, hansı üçünü seçməlidir? AOE-AZ Azərbaycan dilində açıq tipli imtahan cavablarının meyarlar üzrə qiymətləndirilməsini və müəllim baxışına göndəriləcək cavabların seçilməsini araşdırır.

Azərbaycan Dövlət İqtisad Universiteti (UNEC) bu iş üçün AOE-AZ layihəsinə **30 000 AZN daxili tədqiqat qrantı** ayırıb. Layihənin daha geniş istiqamətlərindən biri tələbənin cavabında göstərdiyi anlayışa uyğun növbəti sualı seçməkdir.

## Buxarlanma nümunəsini işə salın

<a name="run-the-scored-answer-example"></a>

Sintetik nümunədə şagird duzlu suyun buxarlanması barədə belə yazır:

> Suyun bir hissəsi qaz halına keçib havaya qarışır.

Bu cümlə suyun qaz halına keçdiyini göstərir. Suyun səthdən buxarlandığı isə cavabda izah olunmur. Əvvəlcədən hazırlanmış qiymətləndirmə təklifində su meyarına **2/2** bal verilir. Müəllim izahın çatışmayan hissəsini qeyd edib balı **1/2**-yə endirir. Bütün cavabın balı **2/5**-dən **1/5**-ə düşür. Proqram ilkin təklifi, müəllim düzəlişini və qüvvədə olan balı göstərir.

Repozitoriyanın kök qovluğundan Python 3.10 və ya daha yeni versiya ilə işlədin:

```sh
python -X utf8 -B -m app.scored_answer_example
```

[Nümunənin mənbə kodu](app/scored_answer_example.py) · [Meyar balları və müəllim düzəlişi üzrə testlər](tests/test_scored_answer.py)

## Hazırlanan məqalə

Eyni müəllim baxışı büdcəsində rubrika üzrə cavabdan gətirilən dəlillərə əsaslanan seçim təsadüfi seçimdən və ya yalnız modelin bildirdiyi riskə əsaslanan seçimdən daha çox ciddi qiymətləndirmə səhvi aşkarlayırmı?

Ciddi səhv ilkin model balı ilə müstəqil ekspert balı arasında **10 ballıq şkalada ən azı 2 bal mütləq fərq** deməkdir. Proqram nümunəsində isə maksimum bal 5-dir.

Pilotda iki sualın hər biri üzrə 16 mövcud cavab və üç müəllim baxışı yeri var. Layihə rəhbərinin məlumatına görə müəllim hər iki rubrikanı təsdiqləyib. Hər seçim qaydası baxışa cəmi altı cavab göndərə bilər. Qaydanın kənarda qoyduğu səhvləri ölçmək üçün 32 cavabın hamısına müstəqil ekspert balı lazımdır. Bu qiymətləndirmə gözlənilir və müqayisə davam edən tədqiqatın bir hissəsidir.

## Qiymətləndirmə məlumatları

Açıq repozitoriyada sintetik nümunələrdən istifadə olunur. Real tələbə cavabları, şəxsiyyəti müəyyənləşdirən məlumatlar, imtahan vərəqlərinin şəkilləri və müəllimin məxfi qeydləri girişə nəzarət olunan, universitetin təsdiqlədiyi məkanda saxlanmalıdır. [Məlumatların saxlanması qaydaları](docs/data-handling.md)

## English summary

AOE-AZ is a UNEC-funded research project on assessing open-ended answers in Azerbaijani. The study compares rubric-evidence-based referral, random selection, and model-reported risk under a fixed instructor review budget. Independent expert grading is pending for the 32-answer pilot. The repository includes a runnable synthetic example of rubric scoring and instructor correction.

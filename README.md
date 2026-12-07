# Adaptive Open-Ended Examiner (AOE-AZ)

**Müəllim 16 cavabdan yalnız üçünü yenidən yoxlaya bilirsə, hansı üçünü seçməlidir?** AOE-AZ Azərbaycan dilində açıq tipli imtahan cavablarının qiymətləndirilməsini və müəllim baxışına göndəriləcək cavabların seçilməsini araşdırır.

Azərbaycan Dövlət İqtisad Universiteti (UNEC) layihəyə **30 000 AZN daxili tədqiqat qrantı** ayırıb. Bu araşdırma üzrə məqalə hazırlanır.

![Dörd sırada 16 cavab vərəqi. Üç vərəq müəllim baxışının büdcəsini göstərmək üçün nümunə olaraq işarələnib.](docs/assets/review-budget.svg)

*Üç işarə baxış büdcəsini göstərir. Vərəqlərin seçimi şərtidir.*

## Bir bal niyə dəyişdi?

<a name="run-the-scored-answer-example"></a>

![Sintetik buxarlanma nümunəsində səth detalı çatışmır. Müəllim su meyarını 2/2-dən 1/2-yə, ümumi balı 2/5-dən 1/5-ə endirir.](docs/assets/evaporation-review.svg)

> Suyun bir hissəsi qaz halına keçib havaya qarışır.

Bu sintetik cavab suyun qaz halına keçdiyini göstərir. Buxarlanmanın səthdə getdiyi izah olunmadığı üçün müəllim su meyarının əvvəlcədən hazırlanmış **2/2** balını **1/2**-yə endirir. Bütün cavabın balı **2/5**-dən **1/5**-ə düşür.

Repozitoriyanın kökündə Python 3.10 və ya daha yeni versiya ilə işlədin.

```sh
python -X utf8 -B -m app.scored_answer_example
```

[Nümunənin mənbə kodu](app/scored_answer_example.py) · [Qiymətləndirmə və müəllim düzəlişi üzrə testlər](tests/test_scored_answer.py)

## Hazırlanan məqalə

Müəllimin baxış yerlərinin sayı eyni qaldıqda, cavabdakı dəlillər və rubrikadakı meyarlar təsadüfi seçimdən və ya yalnız modelin bildirdiyi riskə görə sıralamadan daha çox ciddi qiymətləndirmə səhvi aşkarlamağa kömək edirmi?

Pilotda **ciddi səhv** ilkin bal ilə müstəqil ekspert balı arasında **10 ballıq şkalada ən azı 2 bal mütləq fərqdir**. Yuxarıdakı proqram nümunəsinin maksimum balı 5-dir.

- **İşlək nümunə.** Proqram meyar üzrə ilkin balı, cavabdan dəlili və müəllimin düzəlişini göstərir.
- **Pilot.** İki sualın hər biri üzrə 16 mövcud cavab var. Layihə rəhbərinin məlumatına görə müəllim hər iki rubrikanı təsdiqləyib.
- **Baxış büdcəsi.** Hər seçim qaydası bir sual üzrə 3, iki sual üzrə cəmi 6 cavab seçir.
- **Gözlənilən mərhələ.** Hər qaydanın baxışdan kənarda qoyduğu səhvləri saymaq üçün 32 cavabın hamısı müstəqil ekspert tərəfindən qiymətləndirilməlidir.

Layihənin daha geniş məqsədi tələbənin cavabında göstərdiyi anlayışa uyğun növbəti sualı seçməkdir.

## Qiymətləndirmə məlumatları

Açıq repozitoriyadakı nümunələr sintetikdir. Tələbə cavabları, şəxsiyyəti müəyyənləşdirən məlumatlar, imtahan vərəqləri və məxfi qeydlər girişə nəzarət olunan, universitetin təsdiqlədiyi məkanda saxlanmalıdır. [Məlumatların saxlanması qaydaları](docs/data-handling.md)

## English summary

AOE-AZ is a UNEC-funded research project on open-ended assessment in Azerbaijani. The study compares evidence- and rubric-based review selection with random selection and ranking by model-reported risk. Independent grading of the 32 pilot answers is pending. The repository includes a runnable synthetic example of scoring and instructor correction.

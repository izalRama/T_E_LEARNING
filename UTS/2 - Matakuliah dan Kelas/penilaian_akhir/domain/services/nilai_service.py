class NilaiCalculatorService:

    @staticmethod
    def hitung_nilai_akhir(kehadiran, tugas, uts, uas, bobot):
        return (
            kehadiran * bobot.bobot_kehadiran +
            tugas * bobot.bobot_tugas +
            uts * bobot.bobot_uts +
            uas * bobot.bobot_uas
        ) / 100

    @staticmethod
    def tentukan_grade(nilai):
        if nilai >= 85:
            return "A"
        elif nilai >= 75:
            return "B"
        elif nilai >= 65:
            return "C"
        elif nilai >= 50:
            return "D"
        return "E"

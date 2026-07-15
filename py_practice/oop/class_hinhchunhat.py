class HinhChuNhat:
    def __init__(self, dai, rong):
        self.dai = dai
        self.rong = rong

    def chu_vi_hcn(self):
        return (self.dai + self.rong) * 2

    def dien_tich_hcn(self):
        return self.dai * self.rong
    
    def so_sanh_chu_vi(self, other):
        return self.chu_vi_hcn() - other.chu_vi_hcn()
    
    def so_sanh_dien_tich(self, other):
        return self.dien_tich_hcn() - other.dien_tich_hcn()
    
    def __str__(self):
        return f"HCM[{self.dai, self.rong}]"
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalMedicineItemModifyModel(AlipayModel):
    alipay_store_id: Optional[str] = None
    delivery_id: Optional[str] = None
    insurance_flag: Optional[str] = None
    item_id: Optional[str] = None
    main_image: Optional[str] = None
    name: Optional[str] = None
    original_price: Optional[str] = None
    other_images: Optional[str] = None
    out_item_id: Optional[str] = None
    path: Optional[str] = None
    sale_price: Optional[str] = None
    sale_status: Optional[str] = None
    stock_num: Optional[str] = None
    upc: Optional[str] = None

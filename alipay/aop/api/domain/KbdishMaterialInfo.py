#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbdishMaterialInfo(AlipayModel):
    add_price: Optional[str] = None
    create_user: Optional[str] = None
    ext_info: Optional[str] = None
    material_desc: Optional[str] = None
    material_id: Optional[str] = None
    material_img: Optional[str] = None
    material_name: Optional[str] = None
    material_type: Optional[str] = None
    max_num: Optional[str] = None
    merchant_id: Optional[str] = None
    out_material_id: Optional[str] = None
    public_id: Optional[str] = None
    unit_id: Optional[str] = None
    update_user: Optional[str] = None

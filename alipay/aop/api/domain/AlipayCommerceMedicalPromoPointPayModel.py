#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalPromoPointPayModel(AlipayModel):
    biz_code: Optional[str] = None
    biz_id: Optional[str] = None
    biz_no: Optional[str] = None
    item_id: Optional[str] = None
    kz_info: Optional[str] = None
    lm_order_id: Optional[str] = None
    med_benefit_id: Optional[str] = None
    open_id: Optional[str] = None
    sku_id: Optional[str] = None
    tb_order_id: Optional[str] = None
    user_id: Optional[str] = None

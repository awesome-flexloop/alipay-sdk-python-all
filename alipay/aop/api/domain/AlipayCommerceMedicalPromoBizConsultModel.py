#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalPromoBizConsultModel(AlipayModel):
    biz_code: Optional[str] = None
    biz_id: Optional[str] = None
    item_id: Optional[str] = None
    med_benefit_id: Optional[str] = None
    open_id: Optional[str] = None
    sku_id: Optional[str] = None
    user_id: Optional[str] = None

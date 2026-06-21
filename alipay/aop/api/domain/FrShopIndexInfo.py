#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FrShopIndexInfo(AlipayModel):
    month: Optional[str] = None
    sales_amount_12_m: Optional[str] = None
    sales_amount_1_m: Optional[str] = None
    sales_amount_3_m: Optional[str] = None
    sales_amount_6_m: Optional[str] = None
    sales_amount_mom: Optional[str] = None
    sales_amount_p_12_m_mom: Optional[str] = None
    sales_amount_p_12_m_yoy: Optional[str] = None
    sales_amount_p_3_m_mom: Optional[str] = None
    sales_amount_p_3_m_yoy: Optional[str] = None
    sales_amount_p_6_m_mom: Optional[str] = None
    sales_amount_p_6_m_yoy: Optional[str] = None
    sales_amount_yoy: Optional[str] = None

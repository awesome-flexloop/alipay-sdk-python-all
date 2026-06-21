#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CommodityInfoList(AlipayModel):
    area_code: Optional[str] = None
    basic_amount: Optional[str] = None
    benefit_amout: Optional[str] = None
    category: Optional[str] = None
    commodity_name: Optional[str] = None
    commodity_type: Optional[str] = None
    customer_amount: Optional[str] = None
    directing_url: Optional[str] = None
    display_img_url: Optional[str] = None
    display_name: Optional[str] = None
    end_date: Optional[str] = None
    inventory: Optional[str] = None
    monthly_sale: Optional[str] = None
    out_commodity_id: Optional[str] = None
    start_date: Optional[str] = None
    status: Optional[str] = None
    sub_category: Optional[str] = None
    tags: Optional[str] = None
    total_sale: Optional[str] = None

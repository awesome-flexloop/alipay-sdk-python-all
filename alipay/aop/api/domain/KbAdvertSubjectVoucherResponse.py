#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KbadvertVoucherManual import KbadvertVoucherManual
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KbAdvertSubjectVoucherResponse(AlipayModel):
    brand_name: Optional[str] = None
    city_ids: Optional[str] = None
    cover: Optional[str] = None
    daily_inventory: Optional[str] = None
    gmt_end: Optional[str] = None
    gmt_start: Optional[str] = None
    logo: Optional[str] = None
    manuals: Optional[List[KbadvertVoucherManual]] = None
    merchant_name: Optional[str] = None
    partner_id: Optional[str] = None
    purchase_mode: Optional[str] = None
    shop_ids: Optional[str] = None
    threshold_amount: Optional[str] = None
    total_inventory: Optional[str] = None
    voucher_id: Optional[str] = None
    voucher_name: Optional[str] = None
    voucher_org_value: Optional[str] = None
    voucher_type: Optional[str] = None
    voucher_value: Optional[str] = None

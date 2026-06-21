#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCashvoucherTemplateCreateModel(AlipayModel):
    amount: Optional[str] = None
    brand_name: Optional[str] = None
    extension_info: Optional[str] = None
    floor_amount: Optional[str] = None
    fund_account: Optional[str] = None
    notify_uri: Optional[str] = None
    out_biz_no: Optional[str] = None
    publish_end_time: Optional[str] = None
    publish_start_time: Optional[str] = None
    redirect_uri: Optional[str] = None
    rule_conf: Optional[str] = None
    slogan: Optional[str] = None
    voucher_description: Optional[str] = None
    voucher_quantity: Optional[str] = None
    voucher_type: Optional[str] = None
    voucher_use_scene: Optional[str] = None
    voucher_valid_period: Optional[str] = None

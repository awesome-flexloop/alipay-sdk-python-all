#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SubsidyMoney import SubsidyMoney
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubsidySimpleRequest(AlipayModel):
    acquire_mode: Optional[str] = None
    asset_type_code: Optional[str] = None
    biz_identity: Optional[str] = None
    buyer_user_id: Optional[str] = None
    good_item_id: Optional[str] = None
    install_nums: Optional[str] = None
    installment_biz_info: Optional[str] = None
    investor_id: Optional[str] = None
    ipay_secmerchant: Optional[str] = None
    merge_pay: Optional[str] = None
    mshop_id: Optional[str] = None
    order_amount: Optional[SubsidyMoney] = None
    original_mid: Optional[str] = None
    original_seller_id: Optional[str] = None
    out_order_no: Optional[str] = None
    partner_id: Optional[str] = None
    platform: Optional[str] = None
    platform_type: Optional[str] = None
    sales_product_code: Optional[str] = None
    scene: Optional[str] = None
    secondary_merchant_id: Optional[str] = None
    seller_id: Optional[str] = None
    store_id: Optional[str] = None
    sub_platform_type: Optional[str] = None
    subsidy_biz_code: Optional[str] = None
    total_amount: Optional[SubsidyMoney] = None
    trade_no: Optional[str] = None
    user_id: Optional[str] = None

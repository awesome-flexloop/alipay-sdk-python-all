#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherSubsidyModel(AlipayModel):
    applicable_inst_id_list: Optional[str] = None
    available_count: Optional[str] = None
    discount_buyer_rate: Optional[str] = None
    end_date: Optional[str] = None
    fee_discount_ratio: Optional[str] = None
    fq_product_scene_list: Optional[str] = None
    fq_subsidy_point_operation: Optional[str] = None
    government_subsidy_plat_from_discount: Optional[str] = None
    inst_price_code: Optional[str] = None
    install_num: Optional[str] = None
    min_write_off_num: Optional[str] = None
    show_desc_cashier: Optional[str] = None
    used_scenes: Optional[str] = None
    voucher_id: Optional[str] = None
    voucher_name: Optional[str] = None
    voucher_product_code: Optional[str] = None

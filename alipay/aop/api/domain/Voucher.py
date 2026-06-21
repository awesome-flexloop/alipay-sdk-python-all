#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ClauseTerm import ClauseTerm
from alipay.aop.api.domain.DelayInfo import DelayInfo
from alipay.aop.api.domain.DisplayConfig import DisplayConfig
from alipay.aop.api.domain.ItemInfo import ItemInfo
from alipay.aop.api.domain.UseRule import UseRule
from alipay.aop.api.domain.VoucherDescDetail import VoucherDescDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Voucher(AlipayModel):
    allow_split: Optional[str] = None
    available_amount: Optional[str] = None
    brand_name: Optional[str] = None
    clause_terms: Optional[List[ClauseTerm]] = None
    delay_info: Optional[DelayInfo] = None
    desc: Optional[str] = None
    desc_detail_list: Optional[List[VoucherDescDetail]] = None
    display_config: Optional[DisplayConfig] = None
    donate_flag: Optional[str] = None
    effect_type: Optional[str] = None
    end_time: Optional[str] = None
    ext_info: Optional[str] = None
    item_info: Optional[ItemInfo] = None
    logo: Optional[str] = None
    max_amount: Optional[str] = None
    multi_use_mode: Optional[str] = None
    name: Optional[str] = None
    rate: Optional[str] = None
    relative_time: Optional[str] = None
    rounding_rule: Optional[str] = None
    start_time: Optional[str] = None
    type: Optional[str] = None
    use_instructions: Optional[str] = None
    use_rule: Optional[UseRule] = None
    validate_type: Optional[str] = None
    verify_mode: Optional[str] = None
    voucher_img: Optional[str] = None
    voucher_note: Optional[str] = None
    worth_value: Optional[str] = None

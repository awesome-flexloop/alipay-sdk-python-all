#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InteligentClauseTerm import InteligentClauseTerm
from alipay.aop.api.domain.InteligentDelayInfo import InteligentDelayInfo
from alipay.aop.api.domain.InteligentDisplayConfig import InteligentDisplayConfig
from alipay.aop.api.domain.InteligentItemInfo import InteligentItemInfo
from alipay.aop.api.domain.InteligentUseRule import InteligentUseRule
from alipay.aop.api.domain.InteligentVoucherDescDetail import InteligentVoucherDescDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InteligentVoucher(AlipayModel):
    brand_name: Optional[str] = None
    desc: Optional[str] = None
    donate_flag: Optional[str] = None
    effect_type: Optional[str] = None
    end_time: Optional[str] = None
    ext_info: Optional[str] = None
    inteligent_clause_terms: Optional[List[InteligentClauseTerm]] = None
    inteligent_delay_info: Optional[InteligentDelayInfo] = None
    inteligent_desc_detail_list: Optional[List[InteligentVoucherDescDetail]] = None
    inteligent_display_config: Optional[InteligentDisplayConfig] = None
    inteligent_item_info: Optional[InteligentItemInfo] = None
    inteligent_use_rule: Optional[InteligentUseRule] = None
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
    validate_type: Optional[str] = None
    verify_mode: Optional[str] = None
    voucher_img: Optional[str] = None
    voucher_note: Optional[str] = None
    worth_value: Optional[str] = None

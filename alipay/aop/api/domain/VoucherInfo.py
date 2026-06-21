#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.UseRuleInfo import UseRuleInfo
from alipay.aop.api.domain.ValidDateInfo import ValidDateInfo
from alipay.aop.api.domain.VoucherTermInfo import VoucherTermInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherInfo(AlipayModel):
    can_give_friend: Optional[str] = None
    use_rule: Optional[UseRuleInfo] = None
    valid_date: Optional[ValidDateInfo] = None
    voucher_desc: Optional[str] = None
    voucher_img: Optional[str] = None
    voucher_logo: Optional[str] = None
    voucher_name: Optional[str] = None
    voucher_terms: Optional[List[VoucherTermInfo]] = None
    voucher_type: Optional[str] = None

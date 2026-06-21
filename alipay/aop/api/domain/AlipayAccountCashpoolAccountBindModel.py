#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InstCashPoolAccountMappingVO import InstCashPoolAccountMappingVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAccountCashpoolAccountBindModel(AlipayModel):
    cash_pool_account_mapping_vo_list: Optional[List[InstCashPoolAccountMappingVO]] = None
    cash_pool_id: Optional[str] = None
    operator: Optional[str] = None

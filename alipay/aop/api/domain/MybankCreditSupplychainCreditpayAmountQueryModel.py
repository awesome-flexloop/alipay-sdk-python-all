#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BrandQuotaQueryCondition import BrandQuotaQueryCondition
from alipay.aop.api.domain.Member import Member
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSupplychainCreditpayAmountQueryModel(AlipayModel):
    brand_quota_query_condition: Optional[BrandQuotaQueryCondition] = None
    buyer: Optional[Member] = None
    channel_tag: Optional[str] = None
    mybk_auth_scene_code: Optional[str] = None
    mybk_auth_token: Optional[str] = None
    trace_id: Optional[str] = None

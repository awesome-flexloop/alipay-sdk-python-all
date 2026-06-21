#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MerchantSettleRelationProcessorResponse import MerchantSettleRelationProcessorResponse
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndirectMerchantProcessorResponse(AlipayModel):
    audit_status: Optional[str] = None
    business_status: Optional[str] = None
    industry_template_code: Optional[str] = None
    industry_template_name: Optional[str] = None
    login_id: Optional[str] = None
    logo_url: Optional[str] = None
    merchant_app_id: Optional[str] = None
    merchant_name: Optional[str] = None
    merchant_pid: Optional[str] = None
    merchant_settle_relation_list: Optional[List[MerchantSettleRelationProcessorResponse]] = None
    operator: Optional[str] = None
    phone: Optional[str] = None
    smid: Optional[str] = None
    zm_service_id: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AssetShareSourceInfo import AssetShareSourceInfo
from alipay.aop.api.domain.ExpenseCtrRuleInfo import ExpenseCtrRuleInfo
from alipay.aop.api.domain.StandardConditionInfo import StandardConditionInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceInstitutionExpenseruleCreateModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    asset_share_source_info: Optional[AssetShareSourceInfo] = None
    consume_mode: Optional[str] = None
    enterprise_id: Optional[str] = None
    expense_ctrl_rule_info_list: Optional[ExpenseCtrRuleInfo] = None
    expense_type_sub_category: Optional[str] = None
    institution_id: Optional[str] = None
    open_rule_id: Optional[str] = None
    outer_source_id: Optional[str] = None
    payment_policy: Optional[str] = None
    personal_qrcode_mode: Optional[str] = None
    standard_condition_info_list: Optional[List[StandardConditionInfo]] = None
    standard_desc: Optional[str] = None
    standard_name: Optional[str] = None

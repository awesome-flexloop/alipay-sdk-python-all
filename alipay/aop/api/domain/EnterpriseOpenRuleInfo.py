#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EnterpriseOpenRuleRecordInfo import EnterpriseOpenRuleRecordInfo
from alipay.aop.api.domain.EnterpriseOpenRuleRelationInfo import EnterpriseOpenRuleRelationInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EnterpriseOpenRuleInfo(AlipayModel):
    enterprise_id: Optional[str] = None
    enterprise_open_rule_record_info_list: Optional[List[EnterpriseOpenRuleRecordInfo]] = None
    enterprise_open_rule_relation_info_list: Optional[List[EnterpriseOpenRuleRelationInfo]] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    invoice_rule_id: Optional[str] = None
    invoice_rule_name: Optional[str] = None
    owner_id: Optional[str] = None
    seller_type: Optional[str] = None

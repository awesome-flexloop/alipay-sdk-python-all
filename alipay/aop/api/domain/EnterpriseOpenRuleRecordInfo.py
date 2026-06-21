#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EnterpriseOpenRuleRecordInfo(AlipayModel):
    bill_month_day: Optional[str] = None
    effective_start: Optional[str] = None
    enterprise_id: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    invoice_rule_id: Optional[str] = None
    invoice_rule_record_id: Optional[str] = None
    invoice_title_id: Optional[str] = None
    open_applyer: Optional[str] = None
    open_mode: Optional[str] = None
    open_type: Optional[str] = None
    owner_id: Optional[str] = None
    tag: Optional[str] = None

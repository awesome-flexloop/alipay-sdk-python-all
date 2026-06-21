#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoanapplyDataQueryModel(AlipayModel):
    biz_no: Optional[str] = None
    biz_type: Optional[str] = None
    category: Optional[str] = None
    data_version: Optional[str] = None
    entity_code: Optional[str] = None
    entity_name: Optional[str] = None
    entity_type: Optional[str] = None
    ip_id: Optional[str] = None
    ip_role_id: Optional[str] = None

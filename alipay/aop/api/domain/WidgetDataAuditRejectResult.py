#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WidgetDataAuditRejectResult(AlipayModel):
    audit_memo: Optional[str] = None
    audit_result: Optional[str] = None
    data_id: Optional[str] = None
    mini_app_id: Optional[str] = None
    reject_field_list: Optional[str] = None
    widget_id: Optional[str] = None

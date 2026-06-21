#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SearchBoxBasicInfoModule(AlipayModel):
    apply_no: Optional[str] = None
    box_desc: Optional[str] = None
    fail_reason: Optional[str] = None
    gmt_modified: Optional[str] = None
    latest_audit_box_desc: Optional[str] = None
    module_id: Optional[str] = None
    module_type: Optional[str] = None
    status: Optional[str] = None

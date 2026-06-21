#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceDecorationFeedsFeedbackSyncModel(AlipayModel):
    assign_reason: Optional[str] = None
    company_id: Optional[str] = None
    company_ids: Optional[str] = None
    company_name: Optional[str] = None
    feedback_type: Optional[str] = None
    lead_id: Optional[str] = None
    provider_id: Optional[str] = None
    remark: Optional[str] = None
    status: Optional[str] = None
    valid: Optional[str] = None

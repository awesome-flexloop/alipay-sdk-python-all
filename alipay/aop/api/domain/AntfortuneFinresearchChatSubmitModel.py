#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntfortuneFinresearchChatSubmitModel(AlipayModel):
    bu_unique_id: Optional[str] = None
    business_type: Optional[str] = None
    file_ids: Optional[str] = None
    file_type: Optional[str] = None
    interpret_mode: Optional[str] = None
    question: Optional[str] = None
    session_id: Optional[str] = None
    tenant_id: Optional[str] = None
    urls: Optional[str] = None
    user_framework_code: Optional[str] = None

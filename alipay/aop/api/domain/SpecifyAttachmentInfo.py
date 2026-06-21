#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SpecifyAttachmentInfo(AlipayModel):
    allow_more_uploads: Optional[str] = None
    allow_more_uploads_max_count: Optional[str] = None
    collect_cert_types: Optional[str] = None
    collect_common_codes: Optional[str] = None
    third_party_user_id: Optional[str] = None

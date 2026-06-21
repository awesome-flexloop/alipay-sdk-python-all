#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneClaimAttachmentConfirmModel(AlipayModel):
    claim_report_no: Optional[str] = None
    upload_files: Optional[str] = None

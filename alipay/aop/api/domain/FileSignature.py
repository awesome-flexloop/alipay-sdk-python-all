#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SealPosition import SealPosition
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FileSignature(AlipayModel):
    cert_no: Optional[str] = None
    seal_id: Optional[str] = None
    seal_position: Optional[SealPosition] = None
    seal_type: Optional[str] = None
    sign_reason: Optional[str] = None
    signature_type: Optional[str] = None

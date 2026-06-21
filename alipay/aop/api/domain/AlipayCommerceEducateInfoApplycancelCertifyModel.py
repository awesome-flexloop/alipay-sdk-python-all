#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateInfoApplycancelCertifyModel(AlipayModel):
    cause_code: Optional[str] = None
    cause_msg: Optional[str] = None
    extend_info: Optional[str] = None
    participant_id: Optional[str] = None
    source_id: Optional[str] = None

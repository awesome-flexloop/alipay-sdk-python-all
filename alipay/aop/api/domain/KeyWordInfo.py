#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KeyWordInfo(AlipayModel):
    apply_no: Optional[str] = None
    audit_key_word: Optional[str] = None
    audit_reason: Optional[str] = None
    audit_time: Optional[str] = None
    config_id: Optional[str] = None
    gmt_create: Optional[str] = None
    key_word: Optional[str] = None
    status: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ProtocolPreviewVO(AlipayModel):
    protocol_content: Optional[str] = None
    protocol_file_path: Optional[str] = None
    protocol_name: Optional[str] = None

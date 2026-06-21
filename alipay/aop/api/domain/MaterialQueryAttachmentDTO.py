#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MaterialQueryAttachmentDTO(AlipayModel):
    file_name: Optional[str] = None
    file_path: Optional[str] = None

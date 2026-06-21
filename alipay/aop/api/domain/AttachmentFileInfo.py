#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AttachmentFileInfo(AlipayModel):
    desc: Optional[str] = None
    file_http_url: Optional[str] = None
    file_name: Optional[str] = None
    oss_key: Optional[str] = None

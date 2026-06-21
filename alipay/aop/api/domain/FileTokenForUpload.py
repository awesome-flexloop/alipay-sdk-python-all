#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FileTokenForUpload(AlipayModel):
    access_id: Optional[str] = None
    dir: Optional[str] = None
    expire: Optional[str] = None
    host: Optional[str] = None
    policy: Optional[str] = None
    signature: Optional[str] = None

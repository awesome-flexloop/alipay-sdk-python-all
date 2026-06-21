#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntSignFileRequest(AlipayModel):
    file_http_url: Optional[str] = None
    file_id: Optional[str] = None
    file_key: Optional[str] = None
    file_name: Optional[str] = None
    file_type: Optional[str] = None

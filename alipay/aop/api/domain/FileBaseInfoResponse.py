#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FileBaseInfoResponse(AlipayModel):
    absolute_path: Optional[str] = None
    download_url: Optional[str] = None
    enable: Optional[str] = None
    file_id: Optional[str] = None
    file_name: Optional[str] = None
    file_type: Optional[str] = None
    path: Optional[str] = None

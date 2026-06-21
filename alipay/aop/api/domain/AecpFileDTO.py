#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AliEmployeeDTO import AliEmployeeDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AecpFileDTO(AlipayModel):
    file_size: Optional[str] = None
    id: Optional[str] = None
    name: Optional[str] = None
    preview_url: Optional[str] = None
    upload_time: Optional[str] = None
    uploader: Optional[AliEmployeeDTO] = None
    url: Optional[str] = None

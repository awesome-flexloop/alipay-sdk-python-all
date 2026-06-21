#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FileSignature import FileSignature
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SignDataInfo(AlipayModel):
    data_id: Optional[str] = None
    data_name: Optional[str] = None
    data_type: Optional[str] = None
    file_type: Optional[str] = None
    oss_file_id: Optional[str] = None
    preview_url: Optional[str] = None
    signature_list: Optional[List[FileSignature]] = None
    source_data: Optional[str] = None

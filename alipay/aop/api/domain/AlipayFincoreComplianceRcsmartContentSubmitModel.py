#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FileInfo import FileInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFincoreComplianceRcsmartContentSubmitModel(AlipayModel):
    app_name: Optional[str] = None
    app_token: Optional[str] = None
    biz_code: Optional[str] = None
    file_info_list: Optional[List[FileInfo]] = None
    request_id: Optional[str] = None
    scene_code: Optional[str] = None

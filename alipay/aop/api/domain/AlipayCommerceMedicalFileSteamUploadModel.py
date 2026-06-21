#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalFileSteamUploadModel(AlipayModel):
    biz_no: Optional[str] = None
    file_content: Optional[str] = None
    file_no: Optional[str] = None
    file_type: Optional[str] = None
    scene_type: Optional[str] = None

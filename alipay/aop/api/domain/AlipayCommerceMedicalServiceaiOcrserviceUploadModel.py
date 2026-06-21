#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalServiceaiOcrserviceUploadModel(AlipayModel):
    afts_id: Optional[str] = None
    file_type: Optional[str] = None
    out_pic_id: Optional[str] = None
    out_pic_url: Optional[str] = None
    pic_url: Optional[str] = None
    retry_parsing_task: Optional[str] = None
    system_type: Optional[str] = None
    user_id: Optional[str] = None
    user_type: Optional[str] = None

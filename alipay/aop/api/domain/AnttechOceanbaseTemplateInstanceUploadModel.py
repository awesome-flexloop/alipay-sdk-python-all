#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ObTemplateParamRequest import ObTemplateParamRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechOceanbaseTemplateInstanceUploadModel(AlipayModel):
    biz_id: Optional[str] = None
    biz_key: Optional[str] = None
    biz_type: Optional[str] = None
    channel: Optional[str] = None
    config_id: Optional[str] = None
    file_name: Optional[str] = None
    file_type: Optional[str] = None
    fill_data: Optional[List[ObTemplateParamRequest]] = None
    upload_prefix: Optional[str] = None

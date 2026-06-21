#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudbaseLayerVersionCreateModel(AlipayModel):
    biz_app_id: Optional[str] = None
    biz_env_id: Optional[str] = None
    layer_name: Optional[str] = None
    upload_id: Optional[str] = None
    version_description: Optional[str] = None
    version_display_name: Optional[str] = None
    version_image_list: Optional[str] = None
    version_name: Optional[str] = None

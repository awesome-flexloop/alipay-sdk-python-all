#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AssetItemVersionFeedBackInfo import AssetItemVersionFeedBackInfo
from alipay.aop.api.domain.AssetSubFeedbackInfo import AssetSubFeedbackInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetCallbackInfo(AlipayModel):
    biz_action: Optional[str] = None
    biz_key_value: Optional[str] = None
    callback_infos: Optional[List[AssetSubFeedbackInfo]] = None
    error_code: Optional[str] = None
    error_desc: Optional[str] = None
    feedback_info: Optional[AssetItemVersionFeedBackInfo] = None
    success: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AssetSubFeedbackInfo import AssetSubFeedbackInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AssetResult(AlipayModel):
    assign_item_id: Optional[str] = None
    batch_no: Optional[str] = None
    error_code: Optional[str] = None
    error_desc: Optional[str] = None
    request_id: Optional[str] = None
    sub_feedback_infos: Optional[List[AssetSubFeedbackInfo]] = None
    success: Optional[str] = None

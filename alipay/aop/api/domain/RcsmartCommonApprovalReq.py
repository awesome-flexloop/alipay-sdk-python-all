#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RcsmartSceneContentData import RcsmartSceneContentData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RcsmartCommonApprovalReq(AlipayModel):
    biz_id: Optional[str] = None
    ext_param: Optional[str] = None
    parent_request_id: Optional[str] = None
    request_id: Optional[str] = None
    scene_content_data_list: Optional[List[RcsmartSceneContentData]] = None

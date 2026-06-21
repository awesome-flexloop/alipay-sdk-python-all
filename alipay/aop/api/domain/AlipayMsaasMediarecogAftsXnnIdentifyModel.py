#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ImageInfo import ImageInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMsaasMediarecogAftsXnnIdentifyModel(AlipayModel):
    biz_id: Optional[str] = None
    image_info_list: Optional[List[ImageInfo]] = None
    open_id: Optional[str] = None
    params: Optional[str] = None
    request_type: Optional[str] = None
    user_id: Optional[str] = None

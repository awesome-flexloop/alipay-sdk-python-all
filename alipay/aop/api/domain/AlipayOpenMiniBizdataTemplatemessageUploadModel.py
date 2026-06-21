#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.UserAppBizDataInfo import UserAppBizDataInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniBizdataTemplatemessageUploadModel(AlipayModel):
    biz_data_list: Optional[List[UserAppBizDataInfo]] = None

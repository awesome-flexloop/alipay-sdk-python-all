#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PageInfoDTO import PageInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DatadigitalFincloudFinsaasDesignPagePublishModel(AlipayModel):
    page_info: Optional[PageInfoDTO] = None

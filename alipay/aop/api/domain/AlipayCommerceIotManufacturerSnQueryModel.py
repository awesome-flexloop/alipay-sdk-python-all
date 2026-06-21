#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.TagSnInfoListRequest import TagSnInfoListRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceIotManufacturerSnQueryModel(AlipayModel):
    tag_sn_info_list_request: Optional[List[TagSnInfoListRequest]] = None

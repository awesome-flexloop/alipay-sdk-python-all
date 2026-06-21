#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ExternalInfo import ExternalInfo
from alipay.aop.api.domain.IntlBrandInfo import IntlBrandInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTravelIntlBrandSyncModel(AlipayModel):
    brand_info: Optional[IntlBrandInfo] = None
    external_list: Optional[List[ExternalInfo]] = None
    request_id: Optional[str] = None

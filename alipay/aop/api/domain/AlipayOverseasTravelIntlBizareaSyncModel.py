#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BizAreaDTO import BizAreaDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasTravelIntlBizareaSyncModel(AlipayModel):
    biz_area_info: Optional[BizAreaDTO] = None
    request_id: Optional[str] = None

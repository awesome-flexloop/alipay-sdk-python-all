#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.UniOpenResItemDetailInfos import UniOpenResItemDetailInfos
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UniOpenResItem(AlipayModel):
    detail_info: Optional[str] = None
    detail_infos: Optional[UniOpenResItemDetailInfos] = None
    fail_reason: Optional[str] = None
    open_type: Optional[str] = None
    status: Optional[str] = None

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.UniOpenReqItemDetailInfos import UniOpenReqItemDetailInfos
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UniOpenReqItem(AlipayModel):
    detail_infos: Optional[UniOpenReqItemDetailInfos] = None
    open_type: Optional[str] = None

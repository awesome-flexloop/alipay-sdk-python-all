#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BoardQueryRequest import BoardQueryRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantQipanBoardQueryModel(AlipayModel):
    request_params: Optional[BoardQueryRequest] = None
    scene_code: Optional[str] = None

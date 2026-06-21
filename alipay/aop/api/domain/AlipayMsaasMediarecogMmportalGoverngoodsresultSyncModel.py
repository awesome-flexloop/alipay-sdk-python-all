#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GovernGoodsCheckMessage import GovernGoodsCheckMessage
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMsaasMediarecogMmportalGoverngoodsresultSyncModel(AlipayModel):
    algorithm_id: Optional[str] = None
    check_message: Optional[List[GovernGoodsCheckMessage]] = None
    check_success: Optional[str] = None
    req_id: Optional[str] = None

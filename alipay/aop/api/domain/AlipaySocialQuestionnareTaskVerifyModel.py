#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialQuestionnareTaskVerifyModel(AlipayModel):
    buyer_user_ids: Optional[str] = None
    ext_info: Optional[str] = None
    qstn_id: Optional[str] = None
    rmt_qstn_id: Optional[str] = None

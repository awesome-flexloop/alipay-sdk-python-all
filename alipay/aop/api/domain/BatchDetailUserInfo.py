#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BatchDetailUserInfo(AlipayModel):
    trans_in_entity_biz_type: Optional[str] = None
    trans_in_entity_id: Optional[str] = None
    trans_in_entity_id_type: Optional[str] = None
    trans_out_entity_biz_type: Optional[str] = None
    trans_out_entity_id: Optional[str] = None
    trans_out_entity_id_type: Optional[str] = None

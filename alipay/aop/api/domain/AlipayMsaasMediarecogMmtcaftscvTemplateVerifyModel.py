#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMsaasMediarecogMmtcaftscvTemplateVerifyModel(AlipayModel):
    algorithm_goods_ids: Optional[str] = None
    device_identify_type: Optional[str] = None
    good_count: Optional[str] = None
    machine_type_id: Optional[str] = None
    scene_id: Optional[str] = None
    template_id: Optional[str] = None
    white_list: Optional[str] = None

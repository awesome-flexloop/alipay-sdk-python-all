#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PetMarkIdDTO import PetMarkIdDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsSceneInspetprodHasprofileBatchqueryModel(AlipayModel):
    biz_scene: Optional[str] = None
    channel: Optional[str] = None
    mark_id_list: Optional[List[PetMarkIdDTO]] = None

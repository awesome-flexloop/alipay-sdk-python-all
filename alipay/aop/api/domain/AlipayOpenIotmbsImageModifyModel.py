#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenIotmbsImageModifyModel(AlipayModel):
    image_id_list: Optional[str] = None
    operate_type: Optional[str] = None
    project_id: Optional[str] = None

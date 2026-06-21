#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LabelUpdateDetail import LabelUpdateDetail
from alipay.aop.api.domain.LabelUpdateExtInfo import LabelUpdateExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceNgfeTagSetModel(AlipayModel):
    app_name: Optional[str] = None
    idempotent_id: Optional[str] = None
    l_1_domain_code: Optional[str] = None
    l_2_domain_code: Optional[str] = None
    label_update_ext_info_list: Optional[List[LabelUpdateExtInfo]] = None
    label_update_model_list: Optional[List[LabelUpdateDetail]] = None
    object_id: Optional[str] = None
    object_open_id: Optional[str] = None
    scene: Optional[str] = None
    source: Optional[str] = None

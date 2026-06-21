#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AntdataassetsOdpsColumn import AntdataassetsOdpsColumn
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAntdataassetsUploadjobCreateModel(AlipayModel):
    guid: Optional[str] = None
    odps_columns: Optional[List[AntdataassetsOdpsColumn]] = None

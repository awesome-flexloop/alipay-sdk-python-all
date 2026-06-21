#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ImgFile import ImgFile
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySecurityRiskComplaintProcessFinishModel(AlipayModel):
    id_list: Optional[str] = None
    img_file_list: Optional[List[ImgFile]] = None
    process_code: Optional[str] = None
    remark: Optional[str] = None
    reply_content: Optional[str] = None

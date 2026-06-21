#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ConsumeOutputInfo import ConsumeOutputInfo
from alipay.aop.api.domain.InvoiceOutputInfo import InvoiceOutputInfo
from alipay.aop.api.domain.OcrNormalScanInfo import OcrNormalScanInfo
from alipay.aop.api.domain.OcrPlaneScanInfo import OcrPlaneScanInfo
from alipay.aop.api.domain.OcrTaxiScanInfo import OcrTaxiScanInfo
from alipay.aop.api.domain.OcrTrainScanInfo import OcrTrainScanInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PackageItemOpenInfo(AlipayModel):
    consume_output_info: Optional[ConsumeOutputInfo] = None
    file_download_url: Optional[str] = None
    file_type: Optional[str] = None
    invoice_output_info: Optional[InvoiceOutputInfo] = None
    item_source: Optional[str] = None
    item_sub_type: Optional[str] = None
    item_type: Optional[str] = None
    ocr_normal_scan_info: Optional[OcrNormalScanInfo] = None
    ocr_plane_scan_info: Optional[OcrPlaneScanInfo] = None
    ocr_taxi_scan_info: Optional[OcrTaxiScanInfo] = None
    ocr_train_scan_info: Optional[OcrTrainScanInfo] = None
